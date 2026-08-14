"""Fail-closed publication and evidence-integrity gate for the CVM audit."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path


EXPECTED_REPOSITORY = "icml26-covariance-volume-maximization"
EXPECTED_PAPER_ID = "nfxxgHgWiL"


def load_json(root: Path, relative: str) -> dict[str, object]:
    value = json.loads((root / relative).read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected JSON object: {relative}")
    return value


def text_files(root: Path) -> list[Path]:
    return [
        path
        for path in root.rglob("*")
        if path.is_file() and ".git" not in path.parts and path.suffix.lower() not in {".png", ".pdf", ".svg"}
    ]


def verify(root: Path) -> dict[str, object]:
    readme = (root / "README.md").read_text(encoding="utf-8")
    status = (root / "STATUS.md").read_text(encoding="utf-8")
    claims = (root / "docs/CLAIM_EVIDENCE.md").read_text(encoding="utf-8")
    branches = (root / "docs/BRANCH_AUDIT.md").read_text(encoding="utf-8")
    sources = load_json(root, "sources.json")
    summary = load_json(root, "outputs/cvm_summary.json")
    verification = load_json(root, "outputs/verification.json")

    source_paper = sources["paper"]
    source_access = sources["source_access"]
    source_checks = {
        "paper_id": source_paper["openreview_id"] == EXPECTED_PAPER_ID,
        "paper_title": source_paper["title"]
        == "Covariance Volume Maximization for Embodied Latent Exploration in Deep Reinforcement Learning",
        "authors_present": len(source_paper["authors"]) == 9,
        "primary_urls": all(
            value.startswith("https://openreview.net/")
            for value in (source_paper["openreview_url"], source_paper["pdf_url"])
        ),
        "no_unverified_mirror": source_access["unverified_mirrors_used"] is False,
    }

    text_hits: dict[str, list[str]] = {}
    patterns = {
        "absolute_path": re.compile(r"/(?:Users|home)/"),
        "hf_token": re.compile(r"\bhf_[A-Za-z0-9]{20,}\b"),
        "private_key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    }
    for path in text_files(root):
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for name, pattern in patterns.items():
            if pattern.search(content):
                text_hits.setdefault(name, []).append(str(path.relative_to(root)))

    checks = {
        "repository_name": EXPECTED_REPOSITORY in readme
        and EXPECTED_REPOSITORY in status
        and "name = \"icml26-covariance-volume-maximization\"" in (root / "pyproject.toml").read_text(
            encoding="utf-8"
        ),
        "paper_record": all(source_checks.values()),
        "mechanism_summary": summary["identity_ok"] is True
        and summary["verified"] is True
        and summary["max_err"] < 1e-10
        and summary["ema_breaks"] == 10,
        "independent_verifier": verification["all_checks_pass"] is True
        and all(verification["checks"].values()),
        "claim_boundaries": "C2" in claims
        and "C3" in claims
        and "C4" in claims
        and "NOT_REPRODUCED" in claims,
        "publication_docs": all(
            (root / relative).is_file()
            for relative in (
                "STATUS.md",
                "docs/CLAIM_EVIDENCE.md",
                "docs/BRANCH_AUDIT.md",
                "docs/SOURCE_AUDIT.md",
                "docs/PUBLICATION_GATE.md",
                "docs/research_log.md",
            )
        ),
        "citation_and_thanks": "@inproceedings{wang2026cvm" in readme
        and "## Thank you" in readme,
        "branch_normalization": "`master`" in branches and "`main`" in branches,
        "no_top_level_trackio": not (root / ".trackio").exists(),
        "no_hygiene_hits": not text_hits,
    }
    report = {
        "publication_gate_passed": all(checks.values()),
        "repository": EXPECTED_REPOSITORY,
        "paper": EXPECTED_PAPER_ID,
        "checks": checks,
        "source_checks": source_checks,
        "hygiene_hits": text_hits,
        "claim_statuses": {
            "claim1": "VERIFIED_MECHANISM_ONLY",
            "claim2": "NOT_REPRODUCED",
            "claim3": "NOT_REPRODUCED",
            "claim4": "NOT_REPRODUCED",
        },
    }
    destination = root / "outputs/publication_gate.json"
    destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--skip-producers", action="store_true")
    args = parser.parse_args()
    result = verify(args.root.resolve())
    raise SystemExit(0 if result["publication_gate_passed"] else 1)


if __name__ == "__main__":
    main()
