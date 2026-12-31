# Design Knowledge

A portable library for reverse-engineering visual designs into evidence-based principles, conditional rules, review standards, and annotated reference studies.

## Start here

Pick one [poster](references/posters/README.md), [website screenshot](references/websites/README.md) or [motion reference](references/motion/README.md). Trace what catches your eye first and second. Use that observation to choose a question about scale, type, placement, contrast, or empty space.

- [References](references/README.md) holds the images and observations about particular designs.
- [Practice](practice/README.md) holds methods you can try across designs.
- [Conversation history](conversation-history/2026-12-design.md) preserves the background to earlier studies.

## Running the design-analysis skill

From a checkout of this repository, start your agent **inside this repository** and ask it to "review this layout with design-knowledge-extractor". For direct invocation, use `/design-knowledge-extractor` in Claude Code or `$design-knowledge-extractor` in Codex when it appears in the available skills. The canonical skill lives in `skills/design-knowledge-extractor/`; `.claude/skills/design-knowledge-extractor` and `.agents/skills/design-knowledge-extractor` are directory symlinks for project-level discovery. After pulling, restart the agent or reload its skills if necessary. The agent still needs the actual image/source, and the missing binary assets are documented in the skill README.

## Skill

- [Design Knowledge Extractor](skills/design-knowledge-extractor/SKILL.md)
- [Knowledge and reference documentation](skills/design-knowledge-extractor/references/)
- [Annotation and measurement scripts](skills/design-knowledge-extractor/scripts/)
- [Asset status and missing original images](skills/design-knowledge-extractor/README.md)

The text-based resources have been synced. The original binary images listed in the skill README are still required for full reproduction of annotated boards.
