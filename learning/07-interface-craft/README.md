# Digital interface craft

[Learning index](../README.md) · [Open visual lessons](../index.html)

**Roadmap:** Interface composition; information density; grouping; component and interaction states; responsive composition; accessibility; design systems; complex tools.

The following are ready lessons. The visual browser version includes original simplified sketches and interactive experiments where appropriate.

## UI01 — Group by task, not by decoration

**Objective:** Make labels, values and related actions read as useful task groups.

**Observe before reading:** Compare three miniature settings panels: uniform vertical spacing, task-based proximity and task groups reinforced by thin dividers. Which labels belong to which inputs? What changes when the divider is removed?

[Open visual demonstration](../index.html#UI01)

### Principle

Spatial grouping communicates semantic relationships. Borders and surfaces can reinforce a real object or state, but extra containers can create false groups and waste room. A dense working interface and a narrative landing page have different spacing needs.

### Interpretation

Uniform spacing can make adjacent unrelated elements feel equally related. Deliberate smaller intra-group gaps clarify label and field ownership. A divider helps when space alone is ambiguous; it is not mandatory.

### Experiment

Sketch a settings form with two groups. Remove the borders without changing the content. Regroup with spacing and headings, then test with a long label and one error message.

### Reference study

![Repository reference](../../references/websites/images/78-exhibition-calendar.png)

The repository describes the calendar becoming a list at narrow width. Inspect how semantic identity and grouping remain recognizable despite different layouts.

### Transfer challenge

Apply the same grouping to a table filter bar, then to an editor. Allocate the most room to the primary work rather than blindly copying a compact control panel.

**Exception:** Independent draggable widgets, tables or selected objects may need visible boundaries. Check keyboard focus, error states, zoom and reflow separately from static visual quality.

**Knowledge links:** LAY-02, LAY-03, LAY-06, LAY-09; T06. See the [existing skill knowledge](../../skills/design-knowledge-extractor/references/).

**Progress check:** Explain the effect in your own words, produce a different example, and state when the relationship would not work. Record the artifact and reasoning in [progress.md](../progress.md). No mastery is assumed.
