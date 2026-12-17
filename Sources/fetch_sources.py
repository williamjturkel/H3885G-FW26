#!/usr/bin/env python3
"""
H3885G-FW26 Reproducible Primary-Source Fetcher (Zero-Copyright Manifest)

Downloads open-access OCR text files, transcripts, and short clips directly from
the Internet Archive (archive.org) using Sources/sources_manifest.json, applies
deterministic excerpt slices, logs SHA-256 checksums, and writes a source index CSV.

Uses only the Python 3 standard library. Polite 1.2s delay between Archive requests.

Examples:
  python3 Sources/fetch_sources.py --slice wk01-03 --dest ./course_sources
  python3 Sources/fetch_sources.py --slice all --dest ./course_sources --dry-run
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

USER_AGENT = "H3885G-FW26-SourceFetcher/1.0 (Educational Course Setup)"


def fetch_bytes(identifier: str, remote_name: str, delay: float) -> tuple[bytes, str]:
    url = f"https://archive.org/download/{identifier}/{urllib.parse.quote(remote_name)}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = resp.read()
    head = data[:512].lstrip().lower()
    if head.startswith(b"<!doctype html") or head.startswith(b"<html"):
        raise RuntimeError(f"Unexpected HTML response (possible soft-404) for {url}")
    if delay > 0:
        time.sleep(delay)
    return data, url


def apply_excerpt(raw_text: str, spec: dict, item_url: str) -> str:
    mode = spec["mode"]
    if mode == "slice":
        min_pos = int(spec.get("min_pos", 0))
        ms = re.search(spec["start_regex"], raw_text[min_pos:], re.I)
        if not ms:
            raise RuntimeError(f"Start pattern not found: {spec['start_regex']}")
        s_idx = min_pos + ms.start()
        me = re.search(spec["end_regex"], raw_text[s_idx:], re.I)
        if not me:
            raise RuntimeError(f"End pattern not found: {spec['end_regex']}")
        e_idx = s_idx + (me.end() if spec.get("include_end", True) else me.start())
        return spec.get("header", "") + raw_text[s_idx:e_idx].strip() + "\n"

    if mode == "multi_slice":
        chunks = []
        for part in spec["parts"]:
            min_pos = int(part.get("min_pos", 0))
            ms = re.search(part["start_regex"], raw_text[min_pos:], re.I)
            if not ms:
                raise RuntimeError(f"Start pattern not found: {part['start_regex']}")
            s_idx = min_pos + ms.start()
            me = re.search(part["end_regex"], raw_text[s_idx:], re.I)
            if not me:
                raise RuntimeError(f"End pattern not found: {part['end_regex']}")
            e_idx = s_idx + (me.end() if part.get("include_end", True) else me.start())
            chunks.append(f"{part['label']}\n\n{raw_text[s_idx:e_idx].strip()}")
        return spec.get("header", "") + "\n\n".join(chunks) + "\n"

    if mode == "omit_span":
        min_pos = int(spec.get("min_pos", 0))
        ms = re.search(spec["start_regex"], raw_text[min_pos:], re.I)
        if not ms:
            raise RuntimeError(f"Omit start pattern not found: {spec['start_regex']}")
        s_idx = min_pos + ms.start()
        me = re.search(spec["end_regex"], raw_text[s_idx + 1000:], re.I)
        if not me:
            raise RuntimeError(f"Omit end pattern not found: {spec['end_regex']}")
        e_idx = s_idx + 1000 + me.start()
        omitted = e_idx - s_idx
        note = (
            f"# NOTE: {spec['omission_label']} (~{omitted:,} chars omitted for clean retrieval).\n"
            f"# Full original: {item_url}\n\n"
        )
        return (
            note
            + raw_text[:s_idx].rstrip()
            + f"\n\n[... {spec['omission_label']} (~{omitted:,} chars) ...]\n\n"
            + raw_text[e_idx:].lstrip()
        )

    raise ValueError(f"Unsupported excerpt mode: {mode}")


def main() -> int:
    default_manifest = Path(__file__).with_name("sources_manifest.json")
    parser = argparse.ArgumentParser(
        description="Politely fetch open-access H3885G-FW26 course sources from archive.org."
    )
    parser.add_argument(
        "--slice",
        default="wk01-03",
        help="Slice to fetch: wk01-03, a1-dossier, a1-essay, or all (default: wk01-03).",
    )
    parser.add_argument(
        "--dest",
        type=Path,
        default=Path("./H3885G-FW26-Sources"),
        help="Destination directory for downloaded folders.",
    )
    parser.add_argument("--manifest", type=Path, default=default_manifest)
    parser.add_argument("--delay", type=float, default=1.2, help="Polite delay (seconds) between requests.")
    parser.add_argument("--dry-run", action="store_true", help="List planned downloads without fetching.")
    args = parser.parse_args()

    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    slices = manifest["slices"]
    selected = list(slices.keys()) if args.slice == "all" else [args.slice]
    for s in selected:
        if s not in slices:
            print(f"Unknown slice '{s}'. Available: {', '.join(slices.keys())}, all", file=sys.stderr)
            return 1

    cache: dict[tuple[str, str], tuple[bytes, str]] = {}

    for slice_name in selected:
        slice_cfg = slices[slice_name]
        out_dir = args.dest / slice_cfg["folder"]
        print(f"\n=== Slice: {slice_name} -> {out_dir} ===")
        index_rows = []
        for item in slice_cfg["items"]:
            ident = item["identifier"]
            remote = item["remote_name"]
            local = item["local_name"]
            item_url = f"https://archive.org/details/{ident}"
            if args.dry_run:
                ex = f" [transform: {item['excerpt']['mode']}]" if "excerpt" in item else ""
                print(f"  [DRY RUN] {ident}/{remote} -> {local}{ex}")
                continue

            key = (ident, remote)
            if key not in cache:
                print(f"  Fetching {ident}/{remote} ...", flush=True)
                cache[key] = fetch_bytes(ident, remote, args.delay)
            raw_bytes, dl_url = cache[key]

            out_dir.mkdir(parents=True, exist_ok=True)
            dest_file = out_dir / local
            if "excerpt" in item:
                raw_text = raw_bytes.decode("utf-8", errors="replace")
                final_bytes = apply_excerpt(raw_text, item["excerpt"], item_url).encode("utf-8")
            else:
                final_bytes = raw_bytes
            dest_file.write_bytes(final_bytes)
            sha = hashlib.sha256(final_bytes).hexdigest()
            print(f"    -> {local} ({len(final_bytes):,} bytes, sha256={sha[:12]}...)")

            index_rows.append(
                {
                    "identifier": ident,
                    "title": item["title"],
                    "date": item["date"],
                    "type": item["type"],
                    "file_name": local,
                    "bytes": len(final_bytes),
                    "sha256": sha,
                    "archive_url": item_url,
                    "download_url": dl_url,
                }
            )

        if not args.dry_run and index_rows:
            csv_path = out_dir / f"{slice_name}_source_index.csv"
            with csv_path.open("w", encoding="utf-8", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=list(index_rows[0].keys()))
                writer.writeheader()
                writer.writerows(index_rows)
            print(f"  Wrote index -> {csv_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
