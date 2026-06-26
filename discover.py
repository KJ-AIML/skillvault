#!/usr/bin/env python3
"""Search and discover skills by keyword in name or description."""
import sys
import io
from pathlib import Path

# Fix encoding on Windows
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

SKILLS_DIR = Path(__file__).parent / "skills"

def load_skills():
    skills = []
    for d in sorted(SKILLS_DIR.iterdir()):
        if d.is_dir():
            skill_md = d / "SKILL.md"
            if skill_md.exists():
                text = skill_md.read_text(encoding="utf-8", errors="replace")
                name = d.name
                desc = ""
                in_frontmatter = False
                for line in text.split("\n"):
                    if line.strip() == "---":
                        if in_frontmatter:
                            break
                        in_frontmatter = True
                        continue
                    if in_frontmatter and line.startswith("description:"):
                        desc = line.split("description:", 1)[1].strip().strip('"').strip("'")
                        break
                skills.append((name, desc))
    return skills

def search(skills, query):
    q = query.lower()
    results = [(n, d) for n, d in skills if q in n.lower() or q in d.lower()]
    return results

def main():
    skills = load_skills()
    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
        results = search(skills, query)
        if results:
            for name, desc in results:
                print(f"\n  \033[1m{name}\033[0m")
                print(f"  {desc}")
            print(f"\n  {len(results)} match(es)")
        else:
            print(f"No skills match '{query}'")
    else:
        print(f"Usage: python {sys.argv[0]} <keyword>")
        print(f"  {len(skills)} skills available")

if __name__ == "__main__":
    main()
