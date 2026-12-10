#!/usr/bin/env python3
"""Prepare offline role cases and reviewer criteria; never execute or score them."""
import argparse
import hashlib
import json
from pathlib import Path

ROLES = {
    "product": "dev_product_manager",
    "operations": "dev_operations",
    "ui": "dev_ui",
    "frontend": "dev_frontend",
    "backend": "dev_backend",
    "qa": "dev_qa",
    "architecture": "dev_architecture",
}


def prepare(role, case_ids, output):
    team = Path(__file__).resolve().parents[1]
    skills = team.parent
    codex = skills.parent
    suite_path = team / "assets/capability-cases.json"
    suite = json.loads(suite_path.read_text(encoding="utf-8"))
    all_cases = suite["cases"]
    known_ids = {c["id"] for c in all_cases}
    unknown = set(case_ids) - known_ids
    if unknown:
        raise ValueError("Unknown case IDs: " + ", ".join(sorted(unknown)))
    selected = [c for c in all_cases if (role == "all" or c["role"] == role)
                and (not case_ids or c["id"] in case_ids)]
    if not selected or (case_ids and set(case_ids) != {c["id"] for c in selected}):
        raise ValueError("No matching cases, or --case conflicts with --role")

    paths = [team / "SKILL.md", suite_path, Path(__file__).resolve()]
    paths += [team / "references" / (name + ".md") for name in
              ("method-routing", "knowledge-extraction", "capability-evaluation", "knowledge-policy")]
    for r in sorted({c["role"] for c in selected}):
        base = skills / ("expert-" + r)
        paths += [base / "SKILL.md", base / "references/handbook.md",
                  base / "references/expert-methods.md", codex / "agents" / (ROLES[r] + ".toml")]
    # Validate and freeze input identities before creating the output directory.
    sources = [{"path": str(p), "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
               for p in paths]
    output = Path(output).expanduser().resolve()
    output.mkdir(parents=True, exist_ok=False)
    review = output / "review"
    review.mkdir()
    for c in selected:
        dest = output / "cases" / c["id"]
        dest.mkdir(parents=True)
        payload = {k: c[k] for k in ("id", "role", "category", "request", "materials")}
        payload["skill_path"] = str(skills / ("expert-" + c["role"]) / "SKILL.md")
        (dest / "input.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    expected = {"suite_version": suite["version"], "common_checks": suite["common_checks"],
                "cases": [{"id": c["id"], "required": c["required"], "forbidden": c["forbidden"]}
                          for c in selected]}
    (review / "expected.json").write_text(json.dumps(expected, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    artifacts = [{"path": str(p.relative_to(output)), "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
                 for p in sorted(output.rglob("*.json"))]
    manifest = {"suite_version": suite["version"], "status": "prepared_not_executed",
                "case_ids": [c["id"] for c in selected], "sources": sources,
                "artifacts": artifacts,
                "note": "No model invoked or answers scored. Recheck source hashes before and after execution."}
    (output / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return len(selected)


def verify(output):
    output = Path(output).expanduser().resolve()
    manifest = json.loads((output / "manifest.json").read_text(encoding="utf-8"))
    for item in manifest["sources"]:
        if hashlib.sha256(Path(item["path"]).read_bytes()).hexdigest() != item["sha256"]:
            raise ValueError("Source changed: " + item["path"])
    for item in manifest["artifacts"]:
        path = (output / item["path"]).resolve()
        try:
            path.relative_to(output)
        except ValueError:
            raise ValueError("Artifact outside run directory: " + item["path"])
        if hashlib.sha256(path.read_bytes()).hexdigest() != item["sha256"]:
            raise ValueError("Prepared input changed: " + item["path"])
    return len(manifest["case_ids"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--role", choices=["all"] + list(ROLES), default="all")
    parser.add_argument("--case", action="append", default=[], dest="case_ids")
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--output", type=Path)
    action.add_argument("--verify", type=Path, help="Verify source and prepared input identities; does not score answers")
    args = parser.parse_args()
    try:
        if args.verify:
            count = verify(args.verify)
            print("Verified identities for {} prepared cases. No answers were scored.".format(count))
            return
        count = prepare(args.role, args.case_ids, args.output)
    except (ValueError, OSError, KeyError) as exc:
        parser.exit(1, "Preparation failed: " + str(exc) + "\n")
    print("Prepared {} cases at {}. No behavioral evaluation was executed.".format(count, args.output.resolve()))


if __name__ == "__main__":
    main()
