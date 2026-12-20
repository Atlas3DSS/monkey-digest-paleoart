"""Offline verification, PEP 8, and PEP 257 tests for the paleoart digest."""

from __future__ import annotations

import ast
import json
import unittest
from pathlib import Path

import verify_digest

ROOT = Path(__file__).resolve().parent.parent


class TestMonkeyDigestPaleoart(unittest.TestCase):
    """Validate digest manifest, SHA-256 coverage, hygiene, and style."""

    def test_verify_repository_passes(self) -> None:
        """Offline verifier returns zero errors and expected counts."""
        errors, summary = verify_digest.verify_repository(ROOT)
        self.assertEqual(errors, [])
        self.assertEqual(summary["status"], "OK")
        self.assertFalse(summary["certifies_zero_unknowns"])
        self.assertEqual(summary["layers"], 6)
        self.assertEqual(summary["pvft_gates_passed"], 4)
        self.assertEqual(summary["forced_resolutions"], 0)
        self.assertEqual(summary["hygiene_leaks"], 0)

    def test_manifest_upstream_pins_present(self) -> None:
        """digest.json pins upstream PVFT commit and SHA-256 artifacts."""
        manifest = json.loads(
            (ROOT / "digest.json").read_text(encoding="utf-8")
        )
        upstream = manifest["upstream_pvft"]
        self.assertEqual(
            upstream["repository"],
            "Atlas3DSS/paleoart-constraint-audit-pvft",
        )
        self.assertEqual(len(upstream["commit_sha"]), 40)
        self.assertEqual(len(upstream["prereg_sha256"]), 64)
        self.assertEqual(len(upstream["results_sha256"]), 64)
        self.assertEqual(manifest["sealed_holdouts_exposed"], 0)

    def test_pep8_line_length_and_trailing_whitespace(self) -> None:
        """All Python files respect <=79 chars/line and no trailing spaces."""
        for path in sorted(ROOT.rglob("*.py")):
            if ".git" in path.parts or "__pycache__" in path.parts:
                continue
            rel = str(path.relative_to(ROOT))
            for idx, line in enumerate(
                path.read_text(encoding="utf-8").splitlines(),
                start=1,
            ):
                self.assertLessEqual(
                    len(line),
                    79,
                    f"Line > 79 chars in {rel}:{idx} ({len(line)})",
                )
                self.assertEqual(
                    line,
                    line.rstrip(" \t"),
                    f"Trailing whitespace in {rel}:{idx}",
                )

    def test_pep257_docstrings_via_ast(self) -> None:
        """Every Python module, public class, and public def has docstrings."""
        for path in sorted(ROOT.rglob("*.py")):
            if ".git" in path.parts or "__pycache__" in path.parts:
                continue
            rel = str(path.relative_to(ROOT))
            tree = ast.parse(
                path.read_text(encoding="utf-8"),
                filename=rel,
            )
            self.assertIsNotNone(
                ast.get_docstring(tree),
                f"Missing module docstring in {rel}",
            )
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef):
                    if not node.name.startswith("_"):
                        self.assertIsNotNone(
                            ast.get_docstring(node),
                            f"Missing class docstring: {rel}:{node.name}",
                        )
                elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    if not node.name.startswith("_"):
                        self.assertIsNotNone(
                            ast.get_docstring(node),
                            f"Missing function docstring: {rel}:{node.name}",
                        )


if __name__ == "__main__":
    unittest.main()
