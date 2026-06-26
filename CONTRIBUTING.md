# Contributing to All Agents Skills

## Adding a New Skill

1. **Create a directory** under `skills/` with a kebab-case name that describes what the skill does:
   ```
   skills/my-new-skill/
   ```

2. **Write `SKILL.md`** with at minimum:
   ```yaml
   ---
   name: my-new-skill
   description: "One sentence describing what this skill does and when to trigger it."
   ---
   
   # My New Skill
   
   ## Workflow
   1. Step one...
   2. Step two...
   ```

3. **Add supporting files** (optional):
   - `references/` — guides, templates, checklists
   - `scripts/` — runnable code the skill needs
   - `assets/` — images, icons, binary assets

4. **Test** that the skill loads and triggers correctly.

5. **Submit a PR** with a brief description of what the skill does.

## Skill Design Principles

- **Single responsibility** — one skill, one clear purpose
- **Self-contained** — all references and scripts live inside the skill directory
- **Triggerable** — the description must clearly state when the skill should activate
- **No duplicates** — check existing skills before creating a new one

## License

By submitting a skill, you agree to license it under the MIT License (or include a LICENSE file with your preferred license).
