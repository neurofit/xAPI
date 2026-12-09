"""Fills the "concepts" array of profile.json from the concept files.

Edit verbs, types, extensions, and activities in their own files, then run
    python build_profile.py
to rewrite profile.json with every concept in it, as the xAPI Profiles spec
expects. Everything else in profile.json (prefLabel, versions, ...) is kept.
"""

import json
from pathlib import Path

ROOT = Path(__file__).parent
PROFILE = ROOT / "profile.json"
# Concept files in the order they appear in the profile.
SOURCES = ["verb", "type", "extension", "object"]


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def main():
    profile = load(PROFILE)
    concepts, seen = [], set()
    for folder in SOURCES:
        for path in sorted((ROOT / folder).glob("*.json")):
            doc = load(path)
            if doc.get("@context") != profile["@context"]:
                raise SystemExit(f"{path}: @context differs from profile.json")
            for concept in doc["@graph"]:
                if concept["id"] in seen:
                    raise SystemExit(f"{path}: duplicate id {concept['id']}")
                seen.add(concept["id"])
                concepts.append(concept)

    profile["concepts"] = concepts
    with open(PROFILE, "w", encoding="utf-8", newline="\n") as f:
        json.dump(profile, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"profile.json: {len(concepts)} concepts")


if __name__ == "__main__":
    main()
