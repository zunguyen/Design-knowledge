# Working in the graphic design research lab

Use this repository to help a designer learn from static graphics, posters, typography, illustration, symbols, and website layouts. For investigation, start with the designer’s own reference and question. For learning, no reference is required. “I like this but I don’t know why” is enough. Earlier conversation records describe past projects. Use the current brief to choose what to study.

## Learning mode (no reference required)

When the designer says “teach me something today”, “let’s learn”, or asks for a design challenge, read [learning/README.md](learning/README.md) and [learning/progress.md](learning/progress.md). Choose a ready lesson from the curriculum using documented progress; prioritize C01, CD01, C02, C03 and CD02 for the first sessions. Do not treat blank status as mastery. If the learner has no new reference, use original diagrams and a suitable asset from this repository. Teach with one concrete question, a visual comparison before the answer, first principles, a controlled change where useful, an exception, a real reference, and a transfer exercise. Ask for the designer's own reading and reasoning before declaring understanding. Keep the lesson proportional to the session, and record evidence only when the designer actually supplies it. Distinguish observation, interpretation, and tested outcome. Provide an offline readable lesson (Markdown and, when appropriate, an HTML demo) for retained new learning. Keep the existing lesson IDs and parallel editions aligned. The HTML browser progress is local; it does not automatically update the Markdown journal. The repository is public; avoid pushing private learning notes without explicit intent.

The learner can open `learning/index.html` directly from the local checkout without an AI agent. Do not require them to bring a reference, install a server, or write code to start a lesson.

## Load the design-analysis skill

For requests such as "review this design", "why does this layout work?", "reverse-engineer this poster", "annotate this image", or "extract a design rule", **activate `design-knowledge-extractor`** rather than relying only on this AGENTS.md summary. Its canonical files are in `skills/design-knowledge-extractor/`. Codex discovers the project skill through `.agents/skills/design-knowledge-extractor`; Claude Code discovers it through `.claude/skills/design-knowledge-extractor`. Both are directory symlinks to the canonical folder. Read the actual source image/page and relevant skill references before evaluating; do not praise whitespace or asymmetry without explaining its effect and limits. If discovery fails, read `skills/design-knowledge-extractor/SKILL.md` directly and check that the symlinks resolve in the local checkout. The GitHub copy is not automatically synchronized with any account-installed ChatGPT skill.

## Run a study

1. Open the actual image or rendered page. Identify the detail you are discussing so the designer can find it. Keep the source or filename with the study.
2. Begin with one question. For hierarchy, record what the designer noticed first and second if they have told you. Identify your own reading as yours.
3. Describe what you see, introduce a design term in everyday language, and explain the possible effect. For example, an isolated small word may attract attention because of the space around it. When annotating an image, place notes outside the artwork and point to the relevant details.
4. Suggest one change that would test the explanation. Record the result if tested. Keep an untested idea open. When a lesson transfers, name the conditions in which it helped.

Use the [analysis skill](skills/design-knowledge-extractor/SKILL.md) for detailed study and annotation methods. Keep the explanation proportional to the question.

## Keep the collection usable

Place a study beside its source in [posters](references/posters/README.md) or [websites](references/websites/README.md), and link it from that collection. Use [practice](practice/README.md) for lessons that can be tried on other work. Extend an existing note when it covers the same idea. Preserve the designer’s own comments separately from your interpretation.

## Sync completed work

For a task that changes this repository, check the current branch, upstream and working tree before editing. Review the diff and verify the links or artifacts you changed. Stage the files belonging to the task, including intentional removals. Leave unrelated local edits and machine-generated files out of the commit.

Commit completed changes with a descriptive message and push to the current branch’s upstream unless the user asks to keep the work local. Verify that the remote branch contains the commit and report the branch and commit. If the histories diverge, inspect both sides and preserve concurrent work. Explain any unresolved conflict or access failure. A conversation-only critique needs no commit.
