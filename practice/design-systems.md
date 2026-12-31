# Design system principles

This is my general knowledge about design systems. It holds in any project.

**Each project keeps its own design system.** Tokens, values, class names and component rules live in that project, not here. Use this page to judge and decide. Use the project's files for exact values. If they disagree, the project wins.

## Principles

1. **Choose by role, not by value.** Pick a color, size or corner for its job: action, status, surface, focus. Two values that match today can still mean different things.
2. **Space shows what belongs together.** The gap inside a group is smaller than the gap between groups. Use space and headings before a border or a box.
3. **Color carries meaning.** Use it for actions, status, selection and focus. Decoration needs a reason, and color is never the only signal.
4. **Depth describes the layout.** A card is part of the page. A menu covers it. Only things that cover others should look like they float.
5. **One language for state.** Hover, selected, focus, disabled and error mean the same thing everywhere. Selected stays visible during hover, and keyboard focus is always visible.
6. **Names show the order.** Someone should know which option is stronger from its name alone.
7. **Behavior is part of the design.** Define purpose, states, keyboard use and accessibility together with the look.
8. **Reuse before inventing.** When a treatment repeats, make it shared. When it appears once, keep it local.
9. **Unknowns stay visible.** If the design doesn't say, use an existing rule or ask. Never quietly invent a value.
10. **The brand can change, the principles stay.** Palette, font, density, corners and shadows belong to the brand. Meaning, grouping, behavior and accessibility don't.

## Good starting points

Use these only when a project has no rule yet, and tell me you did.

- **Spacing.** Multiples of 4: 4, 8, 12, 16, 24, 32, 48, 64. The parent owns the gap between its children.
- **Nested corners.** Inner radius is about the outer radius minus the padding, and never rounder than the outer one.
- **Reading text.** Line height of 1.4 to 1.5, and 45 to 75 characters a line.
- **Accessibility.** WCAG 2.2 AA: text contrast of 4.5 to 1, targets of at least 24px, everything reachable by keyboard.

## Starting in a project

Ask one question first: does this project already have its own design system or components?

- **Yes.** Read it first and follow it. Tell me what exists and what is missing.
- **No.** Agree on a small set of roles with me, then record them in that project.
- **A gap.** Suggest one addition at a time, label it as new and wait for my yes.

## Examples that taught me this

These come from real projects. Learn the reasoning, not the values.

**Names.** I questioned `soft` and `subtle` because a designer or agent could read both and still have to guess which was stronger.

**Shared parts.** When I compared SaaS tables, ClickUp style grids and spreadsheets, the useful difference was what people can do. A table presents records. A grid lets people edit and organize cells. A spreadsheet adds calculation. Look at whether a behavior belongs to the basic part, the composition or the product before creating another component.

**State in context.** I asked whether one hover style would work on every surface. The same treatment can look too strong on a wide row and too faint on a small button. Compare both sizes on their real background.

**Smallest fix first.** I wanted an elevation drawing to feel less heavy. Adjusting edge thickness and corner radius was enough, and that feedback applied only to the drawing. Try the smaller change before adding a rule.

**Follow one change through.** A name change can touch Figma, code and docs. See [systems and implementation](../../../../../knowledge/Zu/me/principles.md#systems-and-implementation).
