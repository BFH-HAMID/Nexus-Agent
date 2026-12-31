"""Knowledge Vault — local BM25 retrieval with citations over docs, skills and memory."""

from .core import Chunk, Vault, VaultHit, build_vault, tokenize

__all__ = ["Chunk", "Vault", "VaultHit", "build_vault", "tokenize"]
