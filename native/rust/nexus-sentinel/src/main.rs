//! nexus-sentinel — read-only detector for ransomware-style mass changes (v0.5.0).
//!
//! It never writes to the watched tree. It records file metadata plus a Shannon
//! entropy sample of the first 64 KiB of each file, then compares two snapshots:
//!
//!   nexus-sentinel snapshot DIR OUT.tsv
//!   nexus-sentinel diff OLD.tsv NEW.tsv [--threshold N]
//!   nexus-sentinel version
//!
//! Snapshot format (tab separated, one file per line):
//!   relative/path <TAB> size <TAB> mtime_unix <TAB> entropy_millibits
//!
//! `diff` prints `key=value` lines and exits 0 (ok), 3 (suspicious), 4 (alarm),
//! or 2 on usage / I/O errors.

use std::collections::{BTreeMap, HashMap, HashSet};
use std::env;
use std::fs;
use std::fs::File;
use std::io::{Read, Write};
use std::path::Path;
use std::process::ExitCode;
use std::time::UNIX_EPOCH;

const VERSION: &str = "0.5.0";
const SAMPLE_BYTES: u64 = 65536;
const DEFAULT_THRESHOLD: u64 = 25;
const HIGH_ENTROPY_MILLI: u32 = 7500;
const SNAPSHOT_HEADER: &str = "# nexus-sentinel snapshot v1";
const SKIP_DIRS: [&str; 8] = [
    ".git",
    "node_modules",
    "__pycache__",
    ".venv",
    "venv",
    "dist",
    "build",
    ".pytest_cache",
];
// Formats that are high-entropy by design; they must not count as encrypted writes.
const COMPRESSED_EXTS: [&str; 16] = [
    "zip", "gz", "xz", "zst", "7z", "bz2", "jpg", "jpeg", "png", "gif", "webp", "mp3", "mp4",
    "mkv", "pdf", "woff2",
];
const USAGE: &str = "usage: nexus-sentinel snapshot DIR OUT.tsv | diff OLD.tsv NEW.tsv [--threshold N] | version";

#[derive(Clone, Debug, PartialEq)]
struct Entry {
    size: u64,
    mtime: u64,
    entropy_milli: u32,
}

type Snapshot = BTreeMap<String, Entry>;

/// Shannon entropy of `data` in millibits (0..=8000). Empty input is 0.
fn shannon_milli(data: &[u8]) -> u32 {
    if data.is_empty() {
        return 0;
    }
    let mut counts = [0u64; 256];
    for &byte in data {
        counts[byte as usize] += 1;
    }
    let n = data.len() as f64;
    let mut bits = 0.0f64;
    for &count in counts.iter() {
        if count > 0 {
            let p = count as f64 / n;
            bits -= p * p.log2();
        }
    }
    (bits * 1000.0).round() as u32
}

fn ext_of(rel: &str) -> String {
    let name = rel.rsplit('/').next().unwrap_or(rel);
    match name.rfind('.') {
        Some(idx) if idx > 0 => name[idx + 1..].to_ascii_lowercase(),
        _ => String::new(),
    }
}

fn walk(dir: &Path, rel: &str, snap: &mut Snapshot) {
    let reader = match fs::read_dir(dir) {
        Ok(reader) => reader,
        Err(_) => return,
    };
    let mut entries: Vec<_> = reader.filter_map(|e| e.ok()).collect();
    entries.sort_by_key(|e| e.file_name());
    for entry in entries {
        let name = entry.file_name().to_string_lossy().into_owned();
        if name.contains(['\t', '\n', '\r']) {
            continue;
        }
        let path = entry.path();
        let rel_path = if rel.is_empty() {
            name.clone()
        } else {
            format!("{}/{}", rel, name)
        };
        let meta = match fs::symlink_metadata(&path) {
            Ok(meta) => meta,
            Err(_) => continue,
        };
        let file_type = meta.file_type();
        if file_type.is_symlink() {
            continue; // never follow links out of the tree
        }
        if file_type.is_dir() {
            if SKIP_DIRS.contains(&name.as_str()) {
                continue;
            }
            walk(&path, &rel_path, snap);
        } else if file_type.is_file() {
            let mtime = meta
                .modified()
                .ok()
                .and_then(|t| t.duration_since(UNIX_EPOCH).ok())
                .map(|d| d.as_secs())
                .unwrap_or(0);
            let mut sample = Vec::new();
            let read_ok = File::open(&path)
                .and_then(|f| f.take(SAMPLE_BYTES).read_to_end(&mut sample))
                .is_ok();
            if !read_ok {
                sample.clear();
            }
            snap.insert(
                rel_path,
                Entry {
                    size: meta.len(),
                    mtime,
                    entropy_milli: shannon_milli(&sample),
                },
            );
        }
    }
}

fn take_snapshot(root: &Path) -> Snapshot {
    let mut snap = Snapshot::new();
    walk(root, "", &mut snap);
    snap
}

fn write_snapshot(snap: &Snapshot, out: &Path) -> Result<(), String> {
    let mut text = String::new();
    text.push_str(SNAPSHOT_HEADER);
    text.push('\n');
    for (rel, e) in snap {
        text.push_str(&format!("{}\t{}\t{}\t{}\n", rel, e.size, e.mtime, e.entropy_milli));
    }
    let mut file = File::create(out).map_err(|e| format!("cannot create {}: {}", out.display(), e))?;
    file.write_all(text.as_bytes())
        .map_err(|e| format!("cannot write {}: {}", out.display(), e))
}

fn read_snapshot(path: &Path) -> Result<Snapshot, String> {
    let text = fs::read_to_string(path).map_err(|e| format!("cannot read {}: {}", path.display(), e))?;
    let mut snap = Snapshot::new();
    for (number, line) in text.lines().enumerate() {
        if line.is_empty() || line.starts_with('#') {
            continue;
        }
        let parts: Vec<&str> = line.split('\t').collect();
        if parts.len() != 4 {
            return Err(format!("{}:{}: malformed snapshot line", path.display(), number + 1));
        }
        let parse = |s: &str| -> Result<u64, String> {
            s.parse::<u64>()
                .map_err(|_| format!("{}:{}: bad number", path.display(), number + 1))
        };
        let entry = Entry {
            size: parse(parts[1])?,
            mtime: parse(parts[2])?,
            entropy_milli: parse(parts[3])? as u32,
        };
        snap.insert(parts[0].to_string(), entry);
    }
    Ok(snap)
}

#[derive(Debug, Default)]
struct Report {
    added: u64,
    deleted: u64,
    modified: u64,
    encrypted_like: Vec<String>,
    ext_renames: u64,
}

fn split_dir_stem(rel: &str) -> (String, String) {
    let (dir, name) = match rel.rfind('/') {
        Some(idx) => (&rel[..idx], &rel[idx + 1..]),
        None => ("", rel),
    };
    let stem = match name.rfind('.') {
        Some(idx) if idx > 0 => &name[..idx],
        _ => name,
    };
    (dir.to_string(), stem.to_string())
}

fn join_rel(dir: &str, name: &str) -> String {
    if dir.is_empty() {
        name.to_string()
    } else {
        format!("{}/{}", dir, name)
    }
}

fn diff(old: &Snapshot, new: &Snapshot) -> Report {
    let mut report = Report::default();
    // Files that disappeared, indexed two ways so renames can be spotted:
    //   by full path            -> "notes.txt.locked" appends to "notes.txt"
    //   by (directory, stem)    -> "notes.txt" becomes "notes.lockbit"
    let mut vanished_paths: HashSet<String> = HashSet::new();
    let mut vanished_stems: HashMap<(String, String), HashSet<String>> = HashMap::new();
    for rel in old.keys() {
        if !new.contains_key(rel) {
            report.deleted += 1;
            vanished_paths.insert(rel.clone());
            let (dir, stem) = split_dir_stem(rel);
            vanished_stems
                .entry((dir, stem))
                .or_default()
                .insert(ext_of(rel));
        }
    }
    for (rel, now) in new {
        match old.get(rel) {
            None => {
                report.added += 1;
                if is_rename_of_vanished(rel, &vanished_paths, &vanished_stems) {
                    report.ext_renames += 1;
                }
                if now.entropy_milli >= HIGH_ENTROPY_MILLI
                    && !COMPRESSED_EXTS.contains(&ext_of(rel).as_str())
                {
                    report.encrypted_like.push(rel.clone());
                }
            }
            Some(before) => {
                if before.size != now.size || before.mtime != now.mtime {
                    report.modified += 1;
                    if now.entropy_milli >= HIGH_ENTROPY_MILLI
                        && before.entropy_milli < HIGH_ENTROPY_MILLI
                        && !COMPRESSED_EXTS.contains(&ext_of(rel).as_str())
                    {
                        report.encrypted_like.push(rel.clone());
                    }
                }
            }
        }
    }
    report
}

fn is_rename_of_vanished(
    rel: &str,
    vanished_paths: &HashSet<String>,
    vanished_stems: &HashMap<(String, String), HashSet<String>>,
) -> bool {
    let (dir, stem) = split_dir_stem(rel);
    let name = rel.rsplit('/').next().unwrap_or(rel);
    // Appended extension: "dir/notes.txt" -> "dir/notes.txt.locked".
    for (idx, _) in name.match_indices('.') {
        if idx == 0 {
            continue;
        }
        if vanished_paths.contains(&join_rel(&dir, &name[..idx])) {
            return true;
        }
    }
    // Same stem, different extension: "dir/notes.txt" -> "dir/notes.lockbit".
    let ext = ext_of(rel);
    if let Some(exts) = vanished_stems.get(&(dir, stem)) {
        return exts.iter().any(|old_ext| *old_ext != ext);
    }
    false
}

fn verdict(report: &Report, threshold: u64) -> &'static str {
    let encrypted = report.encrypted_like.len() as u64;
    let worst = report.deleted.max(report.ext_renames).max(encrypted);
    if worst >= threshold {
        "alarm"
    } else if worst >= (threshold / 5).max(3) {
        "suspicious"
    } else {
        "ok"
    }
}

fn cmd_snapshot(dir: &Path, out: &Path) -> Result<u8, String> {
    if !dir.is_dir() {
        return Err(format!("not a directory: {}", dir.display()));
    }
    let snap = take_snapshot(dir);
    write_snapshot(&snap, out)?;
    println!("# files={}", snap.len());
    Ok(0)
}

fn cmd_diff(old_path: &Path, new_path: &Path, threshold: u64) -> Result<u8, String> {
    let old = read_snapshot(old_path)?;
    let new = read_snapshot(new_path)?;
    let report = diff(&old, &new);
    let level = verdict(&report, threshold);
    println!("verdict={}", level);
    println!("added={}", report.added);
    println!("deleted={}", report.deleted);
    println!("modified={}", report.modified);
    println!("encrypted_like={}", report.encrypted_like.len());
    println!("ext_renames={}", report.ext_renames);
    println!("threshold={}", threshold);
    for rel in report.encrypted_like.iter().take(10) {
        println!("sample_encrypted_like={}", rel);
    }
    Ok(match level {
        "alarm" => 4,
        "suspicious" => 3,
        _ => 0,
    })
}

fn parse_threshold(extra: &[String]) -> Result<u64, String> {
    match extra {
        [] => Ok(DEFAULT_THRESHOLD),
        [flag, value] if flag == "--threshold" => value
            .parse::<u64>()
            .ok()
            .filter(|n| *n > 0)
            .ok_or_else(|| "--threshold needs a positive integer".to_string()),
        _ => Err(USAGE.to_string()),
    }
}

fn run(args: &[String]) -> Result<u8, String> {
    match args.first().map(|s| s.as_str()) {
        Some("version") | Some("--version") => {
            println!("{}", VERSION);
            Ok(0)
        }
        Some("snapshot") if args.len() == 3 => {
            cmd_snapshot(Path::new(&args[1]), Path::new(&args[2]))
        }
        Some("diff") if args.len() >= 3 => {
            let threshold = parse_threshold(&args[3..])?;
            cmd_diff(Path::new(&args[1]), Path::new(&args[2]), threshold)
        }
        _ => Err(USAGE.to_string()),
    }
}

fn main() -> ExitCode {
    let args: Vec<String> = env::args().skip(1).collect();
    match run(&args) {
        Ok(code) => ExitCode::from(code),
        Err(message) => {
            eprintln!("nexus-sentinel: {}", message);
            ExitCode::from(2)
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn entry(size: u64, mtime: u64, entropy: u32) -> Entry {
        Entry {
            size,
            mtime,
            entropy_milli: entropy,
        }
    }

    #[test]
    fn entropy_bounds() {
        assert_eq!(shannon_milli(&[]), 0);
        assert_eq!(shannon_milli(&[7u8; 1024]), 0);
        let all: Vec<u8> = (0..=255u8).collect();
        assert_eq!(shannon_milli(&all), 8000);
    }

    #[test]
    fn ext_and_stem() {
        assert_eq!(ext_of("a/b/report.DOCX"), "docx");
        assert_eq!(ext_of(".bashrc"), "");
        assert_eq!(split_dir_stem("a/b/report.docx"), ("a/b".to_string(), "report".to_string()));
    }

    #[test]
    fn detects_mass_delete_and_encrypted_writes() {
        let mut old = Snapshot::new();
        let mut new = Snapshot::new();
        for i in 0..40 {
            old.insert(format!("docs/f{}.txt", i), entry(100, 1, 4000));
        }
        for i in 0..10 {
            new.insert(format!("docs/f{}.txt", i), entry(100, 2, 7900));
        }
        let report = diff(&old, &new);
        assert_eq!(report.deleted, 30);
        assert_eq!(report.modified, 10);
        assert_eq!(report.encrypted_like.len(), 10);
        assert_eq!(verdict(&report, 25), "alarm");
    }

    #[test]
    fn compressed_formats_are_not_flagged() {
        let old = Snapshot::new();
        let mut new = Snapshot::new();
        new.insert("img/photo.jpg".to_string(), entry(10, 1, 7999));
        let report = diff(&old, &new);
        assert!(report.encrypted_like.is_empty());
        assert_eq!(verdict(&report, 25), "ok");
    }

    #[test]
    fn extension_rename_is_counted() {
        let mut old = Snapshot::new();
        let mut new = Snapshot::new();
        old.insert("d/notes.txt".to_string(), entry(5, 1, 4000));
        new.insert("d/notes.txt.locked".to_string(), entry(5, 1, 4000));
        assert_eq!(diff(&old, &new).ext_renames, 1);

        let mut new2 = Snapshot::new();
        new2.insert("d/notes.lockbit".to_string(), entry(5, 1, 4000));
        assert_eq!(diff(&old, &new2).ext_renames, 1);

        let mut unrelated = Snapshot::new();
        unrelated.insert("other/photo.png".to_string(), entry(5, 1, 4000));
        assert_eq!(diff(&old, &unrelated).ext_renames, 0);
    }

    #[test]
    fn threshold_flag_is_validated() {
        assert_eq!(parse_threshold(&[]).unwrap(), DEFAULT_THRESHOLD);
        let zero = vec!["--threshold".to_string(), "0".to_string()];
        let bogus = vec!["--bogus".to_string(), "3".to_string()];
        assert!(parse_threshold(&zero).is_err());
        assert!(parse_threshold(&bogus).is_err());
    }
}
