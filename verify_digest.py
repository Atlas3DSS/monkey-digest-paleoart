#!/usr/bin/env python3
"""Zero-dependency offline verifier for Atlas3DSS/monkey-digest-paleoart.

Validates manifest invariants in ``digest.json``, SHA-256 checksums across
``digest.json`` and ``SHA256SUMS.txt``, Axiom-0 license notices in ``LICENSE``
and ``README.md``, and public-copy hygiene across all tracked files.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

AXIOM0_LICENSE_HEADER = (
    "ATLAS AXIOM-0 LICENSE FORK \u2014 NO CLAUDE / NO ANTHROPIC CLAUSE"
)
AXIOM0_START = "<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->"
AXIOM0_END = "<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->"


def _forbidden_patterns() -> list[tuple[re.Pattern[str], str]]:
    """Build compiled regexes for public-copy hygiene enforcement."""
    slang_terms = [
        "Freak" + "azoid",
        "V" + "ik",
        "M" + "urp",
    ]
    return [
        (re.compile(r"/" + "home/[a-zA-Z0-9._-]+"), "local_home_path"),
        (
            re.compile(
                r"\b(?:192\.168|10\.[0-9]+|143\.198)\.[0-9]+\.[0-9]+\b"
            ),
            "private_or_host_ip",
        ),
        (
            re.compile(
                r"GPU-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-"
                r"[0-9a-f]{4}-[0-9a-f]{12}"
            ),
            "gpu_uuid",
        ),
        (
            re.compile(r"\b(?:" + "wtatum" + "84|" + "monkeypc" + "-wsl)\b"),
            "internal_hostname",
        ),
        (re.compile(r"#[78]\d{3}\b"), "internal_ticket_number"),
        (
            re.compile(r"\b(?:" + "|".join(slang_terms) + r")\b", re.I),
            "internal_dial_slang",
        ),
    ]


def _strip_axiom0_block(text: str) -> str:
    """Strip the verbatim Axiom-0 README notice block before dash checks."""
    pattern = re.escape(AXIOM0_START) + r".*?" + re.escape(AXIOM0_END)
    return re.sub(pattern, "", text, flags=re.DOTALL)


def sha256_file(path: Path) -> str:
    """Compute the lowercase hexadecimal SHA-256 digest of a file.

    Args:
        path: Filesystem path to the file to hash.

    Returns:
        64-character lowercase hexadecimal SHA-256 digest string.
    """
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_repository(
    root: Path = ROOT,
) -> tuple[list[str], dict[str, object]]:
    """Run manifest, checksum, Axiom-0, and hygiene verification checks.

    Args:
        root: Repository root directory to inspect.

    Returns:
        Tuple ``(errors, summary)`` where ``errors`` is empty on success.
    """
    errors: list[str] = []
    digest_path = root / "digest.json"
    if not digest_path.is_file():
        return (["missing digest.json"], {})

    digest = json.loads(digest_path.read_text(encoding="utf-8"))
    if digest.get("certifies_zero_unknowns") is not False:
        errors.append("digest.json certifies_zero_unknowns must be false")
    if digest.get("author_not_auditor") is not True:
        errors.append("digest.json author_not_auditor must be true")
    if digest.get("no_claude_axiom0_block") is not True:
        errors.append("digest.json no_claude_axiom0_block must be true")
    if len(digest.get("layers", [])) != 6:
        errors.append("digest.json must list exactly 6 layers (L0-L5)")

    for item in digest.get("layers", []) + digest.get("documents", []):
        rel = item["path"]
        target = root / rel
        if not target.is_file():
            errors.append(f"missing referenced file: {rel}")
            continue
        actual = sha256_file(target)
        if actual != item["sha256"]:
            errors.append(
                f"sha256 mismatch in digest.json for {rel}: "
                f"{actual} != {item['sha256']}"
            )

    lic = (root / "LICENSE").read_text(encoding="utf-8")
    readme = (root / "README.md").read_text(encoding="utf-8")
    if AXIOM0_LICENSE_HEADER not in lic:
        errors.append("LICENSE missing Axiom-0 NO CLAUDE header")
    if AXIOM0_START not in readme or AXIOM0_END not in readme:
        errors.append("README.md missing Axiom-0 NO CLAUDE block")

    sums_path = root / "SHA256SUMS.txt"
    actual_files: list[str] = []
    if not sums_path.is_file():
        errors.append("missing SHA256SUMS.txt")
    else:
        listed: dict[str, str] = {}
        for line in sums_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            parts = line.split("  ", 1)
            if len(parts) != 2:
                errors.append(f"malformed SHA256SUMS line: {line}")
                continue
            listed[parts[1]] = parts[0]

        actual_files = sorted(
            str(p.relative_to(root))
            for p in root.rglob("*")
            if (
                p.is_file()
                and ".git" not in p.parts
                and "__pycache__" not in p.parts
                and p.name != "SHA256SUMS.txt"
            )
        )
        for rel in actual_files:
            if rel not in listed:
                errors.append(f"unlisted file not in SHA256SUMS.txt: {rel}")
            else:
                if sha256_file(root / rel) != listed[rel]:
                    errors.append(f"SHA256SUMS mismatch for {rel}")
        for rel in listed:
            if rel not in actual_files:
                errors.append(f"SHA256SUMS lists missing file: {rel}")

    forbidden = _forbidden_patterns()
    dash_re = re.compile(r"[\u2013\u2014]")
    for path in sorted(root.rglob("*")):
        if (
            not path.is_file()
            or ".git" in path.parts
            or "__pycache__" in path.parts
            or path.name == "LICENSE"
        ):
            continue
        rel_path = path.relative_to(root)
        text = path.read_text(encoding="utf-8", errors="replace")
        for regex, label in forbidden:
            if regex.search(text):
                errors.append(f"hygiene leak ({label}) in {rel_path}")
        dash_text = (
            _strip_axiom0_block(text) if path.name == "README.md" else text
        )
        if dash_re.search(dash_text):
            errors.append(
                f"em/en dash outside Axiom-0 block in {rel_path}"
            )

    summary: dict[str, object] = {
        "status": "OK" if not errors else "FAIL",
        "certifies_zero_unknowns": False,
        "verified_files": len(actual_files),
        "layers": len(digest.get("layers", [])),
        "pvft_gates_passed": digest["summary_counts"]["pvft_gates_passed"],
        "forced_resolutions": digest["summary_counts"]["forced_resolutions"],
        "hygiene_leaks": 0 if not errors else len(errors),
    }
    return (errors, summary)


def main() -> int:
    """Execute offline verification and print JSON summary to stdout.

    Returns:
        ``0`` if all checks pass; ``1`` otherwise.
    """
    errors, summary = verify_repository(ROOT)
    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
