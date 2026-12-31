"""Embedding-free local retrieval: BM25 + title/heading boost + phrase bonus.

The vault indexes Markdown, YAML, Python and text files under a workspace
(plus optional extra directories), splits them into overlapping chunks on
paragraph/heading boundaries, and answers queries with cited snippets. No API
key, no network call, no vector database — useful offline and as a grounding
source for prompts.
"""

from __future__ import annotations

import json
import math
import re
from collections import Counter
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Iterable

DEFAULT_EXTENSIONS = {".md", ".txt", ".yaml", ".yml", ".py", ".json", ".toml"}
SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", "build", "dist",
             ".mypy_cache", ".pytest_cache", "assets", "out", "target"}
WORD = re.compile(r"[a-zA-Z0-9_\u0980-\u09ff]{2,}")
STOP = frozenset({
    "the", "and", "for", "with", "that", "this", "from", "are", "was", "were", "has", "have",
    "how", "what", "which", "where", "when", "why", "can", "should", "would", "could", "into",
    "your", "our", "about", "than", "then", "there", "their", "also", "not", "but", "all",
})


def tokenize(text: str) -> list[str]:
    """Lowercase word tokens, keeping Bangla and identifier characters."""
    return [w for w in WORD.findall(text.lower()) if w not in STOP and not w.isdigit()]


@dataclass(frozen=True)
class Chunk:
    chunk_id: str
    path: str
    title: str
    heading: str
    line: int
    text: str
    tokens: tuple[str, ...] = ()

    def to_dict(self) -> dict[str, Any]:
        return {"chunk_id": self.chunk_id, "path": self.path, "title": self.title,
                "heading": self.heading, "line": self.line, "text": self.text}

    def citation(self) -> str:
        return f"{self.path}:{self.line}"


@dataclass(frozen=True)
class VaultHit:
    chunk: Chunk
    score: float
    matched: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        return {"chunk": self.chunk.to_dict(), "score": round(self.score, 4),
                "matched": list(self.matched), "citation": self.chunk.citation()}


def _split(text: str, max_chars: int = 1400, overlap: int = 120) -> list[tuple[int, str, str]]:
    """Split into (line_number, heading, body) chunks on blank-line boundaries."""
    lines = text.splitlines()
    blocks: list[tuple[int, str, str]] = []
    buf: list[str] = []
    start = 1
    heading = ""
    for idx, line in enumerate(lines, 1):
        if line.startswith("#"):
            heading = line.lstrip("# ").strip()
        if not line.strip():
            if buf:
                body = "\n".join(buf).strip()
                if body:
                    blocks.append((start, heading, body))
                buf, start = [], idx + 1
            continue
        if not buf:
            start = idx
        buf.append(line)
        if sum(len(x) for x in buf) >= max_chars:
            body = "\n".join(buf).strip()
            if body:
                blocks.append((start, heading, body))
            tail = buf[-3:] if overlap else []
            buf = tail
            start = max(1, idx - len(tail) + 1)
    if buf:
        body = "\n".join(buf).strip()
        if body:
            blocks.append((start, heading, body))
    return blocks


class Vault:
    """BM25 index over local documents."""

    def __init__(self, root: Path, *, extensions: Iterable[str] = DEFAULT_EXTENSIONS,
                 k1: float = 1.5, b: float = 0.75):
        self.root = Path(root).resolve()
        self.extensions = {e.lower() for e in extensions}
        self.k1, self.b = k1, b
        self.chunks: list[Chunk] = []
        self._df: Counter[str] = Counter()
        self._avg_len = 0.0
        self._indexed = False

    def index(self, paths: Iterable[Path] | None = None, *, extra_dirs: Iterable[Path] = ()) -> "Vault":
        base = [self.root, *[Path(p) for p in extra_dirs]]
        files: list[Path] = []
        if paths is not None:
            files = [Path(p) for p in paths]
        else:
            for start in base:
                start = start.resolve()
                if start.is_file():
                    files.append(start)
                elif start.is_dir():
                    for path in start.rglob("*"):
                        if not path.is_file() or path.suffix.lower() not in self.extensions:
                            continue
                        rel_parts = path.relative_to(start).parts if start == self.root else path.parts
                        if any(p in SKIP_DIRS for p in rel_parts):
                            continue
                        if path.stat().st_size > 2_000_000:
                            continue
                        files.append(path)
        chunks: list[Chunk] = []
        for path in sorted(set(files)):
            try:
                text = path.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                continue
            try:
                display = path.relative_to(self.root).as_posix()
            except ValueError:
                display = str(path)
            title = display.split("/")[-1]
            for line, heading, body in _split(text):
                toks = tuple(tokenize(f"{title} {heading} {body}"))
                if not toks:
                    continue
                chunks.append(Chunk(
                    chunk_id=f"{display}#{line}",
                    path=display, title=title, heading=heading, line=line,
                    text=body[:2000], tokens=toks,
                ))
        self.chunks = chunks
        df: Counter[str] = Counter()
        for ch in chunks:
            df.update(set(ch.tokens))
        self._df = df
        self._avg_len = (sum(len(ch.tokens) for ch in chunks) / len(chunks)) if chunks else 0.0
        self._indexed = True
        return self

    def search(self, query: str, *, limit: int = 8, path_prefix: str = "") -> list[VaultHit]:
        if not self._indexed:
            self.index()
        terms = list(dict.fromkeys(tokenize(query)))
        if not terms:
            return []
        n = len(self.chunks)
        q_lower = query.lower()
        hits: list[VaultHit] = []
        for ch in self.chunks:
            if path_prefix and not ch.path.startswith(path_prefix):
                continue
            counts = Counter(ch.tokens)
            length = len(ch.tokens) or 1
            score = 0.0
            matched: list[str] = []
            for term in terms:
                freq = counts.get(term, 0)
                if not freq:
                    continue
                matched.append(term)
                df = self._df.get(term, 0)
                idf = math.log(1.0 + (n - df + 0.5) / (df + 0.5))
                denom = freq + self.k1 * (1 - self.b + self.b * length / (self._avg_len or 1.0))
                weight = idf * (freq * (self.k1 + 1)) / denom
                if term in ch.heading.lower() or term in ch.title.lower():
                    weight *= 1.6
                score += weight
            if q_lower in ch.text.lower():
                score += 2.0
            if matched:
                hits.append(VaultHit(ch, score, tuple(matched)))
        hits.sort(key=lambda h: (-h.score, h.chunk.chunk_id))
        return hits[:limit]

    def answer_bundle(self, query: str, *, limit: int = 6) -> dict[str, Any]:
        """Grounding bundle with explicit citations and a compact prompt block."""
        hits = self.search(query, limit=limit)
        lines = []
        for i, hit in enumerate(hits, 1):
            lines.append(f"[{i}] {hit.chunk.citation()} — {hit.chunk.heading or hit.chunk.title}\n"
                         f"{hit.chunk.text[:600]}")
        return {
            "query": query,
            "citations": [h.to_dict() for h in hits],
            "context": "\n\n".join(lines),
            "grounded": bool(hits),
        }

    def stats(self) -> dict[str, Any]:
        return {
            "root": str(self.root),
            "chunks": len(self.chunks),
            "documents": len({c.path for c in self.chunks}),
            "vocabulary": len(self._df),
            "avg_chunk_tokens": round(self._avg_len, 2),
            "indexed": self._indexed,
        }

    def save(self, path: Path) -> None:
        """Export chunks to JSON for inspection or downstream indexing."""
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps([c.to_dict() for c in self.chunks], indent=2,
                                   ensure_ascii=False), encoding="utf-8")


def build_vault(root: Path, *, extra_dirs: Iterable[Path] = ()) -> Vault:
    return Vault(root).index(extra_dirs=extra_dirs)
