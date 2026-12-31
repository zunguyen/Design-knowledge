# Motion & interaction

[Learning index](../README.md) · [Open visual lessons](../index.html)

**Roadmap:** Duration and timing; easing; anticipation and follow-through; stagger; hierarchy; spatial continuity; choreography; reduced motion and implementation.

The following are ready lessons. The visual browser version includes original simplified sketches and interactive experiments where appropriate.

## M01 — Same distance, different timing

**Objective:** Distinguish duration from the distribution of motion over time.

**Observe before reading:** Scrub the progress control. All three dots start and end at the same positions. Compare their progress at one-quarter, half and three-quarters of the duration.

[Open visual demonstration](../index.html#M01)

### Principle

Two objects can travel the same distance in the same duration but feel different because their speed changes differently. Linear movement distributes progress uniformly; ease-out covers more distance early and settles; ease-in starts slowly and accelerates. The intended action determines which serves it.

### Interpretation

At halfway, the linear dot has traveled half the distance; a quadratic ease-out has traveled three quarters and ease-in one quarter. These are explicit mathematical teaching curves, not measurements of the repository animation.

### Experiment

Scrub forward and backward slowly, then try the optional play button. Explain how the speed of each mark changes, rather than only where it ends up.

### Reference study

![Repository reference](../../references/motion/photo-ring-around-a-question.gif)

The saved reference shows a photo ring slowing to a stop. Its recording is scroll-dependent; the exact implementation and easing are unverified.

### Transfer challenge

Sketch an entering panel and a departing item. Choose timing for each according to where attention should go and how quickly the interaction must respond.

**Exception:** Easing cannot compensate for a transition that delays a frequent task. Offer reduced-motion alternatives and avoid requiring motion to reveal essential information.

**Knowledge links:** practice/product-ui.md; recorded motion reference; teaching curve. See the [existing skill knowledge](../../skills/design-knowledge-extractor/references/).

**Progress check:** Explain the effect in your own words, produce a different example, and state when the relationship would not work. Record the artifact and reasoning in [progress.md](../progress.md). No mastery is assumed.
