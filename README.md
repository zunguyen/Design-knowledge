# Design Knowledge

A personal visual design school and research lab: learn visual principles, investigate existing designs, and practice independent creative judgment. The reference library and analysis skill retain evidence-based principles, conditional rules, review standards, and annotated studies.

## Learn without bringing a reference

Open [learning/index.html](learning/index.html) in a browser from your local checkout for ten visual lessons, interactive experiments and progress tracking. No server or AI is required. On GitHub, read the [learning curriculum](learning/README.md) and [progress journal](learning/progress.md) in Markdown.

Start with composition C01 and conceptual design CD01. Use **Learn** for curriculum-driven study, **Investigate** for reference analysis, and **Practice** for transfer challenges. See [learning/README.md](learning/README.md) for the seven disciplines and proposed roadmap.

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
