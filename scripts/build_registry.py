#!/usr/bin/env python3
"""Build the indexed skill registry without changing any skill content."""
from __future__ import annotations

import hashlib
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_catalog import parse_frontmatter, skill_files  # noqa: E402

SOURCE_HINTS = {
    "01-Core-Workflows": "Multiple upstream workflow repositories; see registry/SOURCES_MANIFEST.json",
    "02-Architecture-Quality": "Multiple upstream architecture and quality repositories; see registry/SOURCES_MANIFEST.json",
    "03-UI-UX-Design": "Multiple upstream UI/UX repositories and documented libraries; see registry/SOURCES_MANIFEST.json",
    "04-Web-Frameworks": "vercel-labs/agent-skills",
    "05-AI-Infrastructure": "Multiple upstream AI infrastructure repositories; see registry/SOURCES_MANIFEST.json",
    "06-Code-Analysis": "Graphify-Labs/graphify",
    "07-SEO-Marketing": "AgriciDaniel/claude-seo",
    "08-Security-Auditing": "Multiple upstream security repositories; see registry/SOURCES_MANIFEST.json",
}

# These terms improve routing without requiring every SKILL.md to be opened by an agent.
CATEGORY_TERMS = {
    "01-Core-Workflows": "workflow delivery planning architecture",
    "02-Architecture-Quality": "architecture quality testing performance code review",
    "03-UI-UX-Design": "ui ux design interface frontend visual brand",
    "04-Web-Frameworks": "web framework react nextjs frontend",
    "05-AI-Infrastructure": "ai llm model inference router infrastructure",
    "06-Code-Analysis": "code analysis static analysis graph dependency",
    "07-SEO-Marketing": "seo marketing content geo search",
    "08-Security-Auditing": "security audit vulnerability threat sast supply chain",
    "09-Mobile-Development": "mobile android ios flutter react native",
    "10-Backend-Engineering": "backend server service api",
    "11-Database-Engineering": "database sql postgres supabase migration",
    "12-DevOps-Cloud": "devops cloud deploy docker ci cd infrastructure",
    "13-SaaS-Architecture": "saas multi tenant billing subscription architecture",
    "14-API-Integrations": "api integration webhook oauth connector",
    "15-Testing-QA": "testing qa playwright browser acceptance regression",
    "16-AI-Application-Engineering": "ai application agents rag prompt evaluation",
    "17-Financial-Engineering": "finance financial trading accounting risk",
    "18-Kayan-Project-Skills": "kayan project product business",
}


def tokens(*values: str) -> list[str]:
    raw = " ".join(values).lower()
    found = re.findall(r"[\w\u0600-\u06ff]+", raw, flags=re.UNICODE)
    return sorted({token for token in found if len(token) > 1})


def indexed_skill_files() -> list[Path]:
    """Return active skills and upstream skills for indexing, never for bulk loading."""
    return sorted(path for path in ROOT.rglob("SKILL.md") if ".git" not in path.parts)


def main() -> int:
    records = []
    generated = date.today().isoformat()
    for path in indexed_skill_files():
        metadata, errors = parse_frontmatter(path)
        rel = path.relative_to(ROOT)
        category = rel.parts[0]
        scope = "upstream-archive" if category == "upstream-addons" else "active-catalog"
        if errors and scope == "active-catalog":
            print("Invalid active skill:", path, file=sys.stderr)
            for error in errors:
                print(" ", error, file=sys.stderr)
            return 1
        if errors:
            # Preserve every upstream entry in the index without making it active.
            metadata = {
                "name": path.parent.name,
                "description": "Upstream archived skill; inspect only after explicit selection.",
            }
        source_repository = SOURCE_HINTS.get(category)
        if rel.as_posix() in {
            "01-Core-Workflows/salem-eight-step-delivery/SKILL.md",
            "07-SEO-Marketing/brand-reel-pilot/SKILL.md",
            "15-Testing-QA/playwright-testing/SKILL.md",
        }:
            source_repository = "Kayan Soft (original)"
        if rel.as_posix() == "08-Security-Auditing/security-audit-27/SKILL.md":
            source_repository = "user-provided specification"
        content = path.read_text(encoding="utf-8")
        skill_id = rel.as_posix().removesuffix("/SKILL.md")
        search_terms = tokens(skill_id.replace("/", " "), metadata["name"], metadata["description"], CATEGORY_TERMS.get(category, ""))
        records.append({
            "id": skill_id,
            "name": metadata["name"],
            "description": metadata["description"],
            "summary": metadata["description"],
            "keywords": search_terms,
            "path": rel.as_posix(),
            "category": category,
            "scope": scope,
            "discoverable_by_default": scope == "active-catalog",
            "content_sha256": hashlib.sha256(content.encode("utf-8")).hexdigest(),
            "when_to_use": None,
            "required_tools": [],
            "supported_platforms": ["generic-agent"],
            "dependencies": [],
            "source": {
                "repository": source_repository,
                "upstream_path": None,
                "commit_or_tag": None,
                "license": None,
                "copied_verbatim": True,
                "last_reviewed": None,
            },
            "verification": {
                "status": "catalog-validated",
                "checked_at": generated,
                "notes": "Metadata, path, and local Markdown links are checked by scripts/validate_catalog.py; upstream provenance requires source-level review.",
            },
        })
    records.sort(key=lambda item: item["path"])
    payload = {
        "schema_version": "2.0",
        "generated_at": generated,
        "catalog": "KAYANSTOR/kayan-skill",
        "skill_count": len(records),
        "agent_read_policy": "READ_INDEX_FIRST__LOAD_ONE_EXACT_SKILL_ONLY",
        "skills": records,
    }
    output = ROOT / "registry" / "SKILLS_REGISTRY.json"
    output.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(records)} indexed skills to {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
