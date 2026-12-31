# Component motion recipes

Starting values from my Motion Lab, collected from Base UI, Radix, Emil Kowalski, Sonner, Vaul and others.

**Which numbers to use.** Follow the project's own motion first. Use this table to learn, or when a project has nothing yet and I approve the values.

| Component | What moves | Duration | Easing |
| --- | --- | --- | --- |
| **Button press** | scale, from 1 to 0.97 | 160ms | Strong ease-out |
| **Tooltip** | opacity, and scale from 0.97 to 1 | 125ms | Strong ease-out |
| **Dropdown menu and popover** | opacity, and scale from 0.95 to 1 | 150 to 200ms | Strong ease-out |
| **Dialog** | Dialog: opacity, and scale from 0.96 to 1. Backdrop: opacity only | 200ms to open, 150ms to close | Strong ease-out |
| **Drawer and bottom sheet** | translate, from 100% (off screen) to 0 | 500ms | cubic-bezier(0.32, 0.72, 0, 1), the iOS sheet curve |
| **Toast** | opacity, and translate from just below the bottom edge (its own height plus the 14px gap) to 0 | 400ms | ease |
| **Accordion** | grid-template-rows, from 0fr to 1fr | 250 to 300ms | ease-out |
| **Tabs indicator** | translate of one shared highlight | 250ms | ease-in-out, because it moves from one spot to another on screen |
| **Switch** | Knob: translate. Track: background-color | 150ms | Strong ease-out |
| **Icon swap** | opacity, scale from 0.5 to 1, and blur from 4px to 0 | 200ms | Strong ease-out |
| **List that appears in order** | opacity, and translate from 8px below | 300ms per row, 50ms gap between rows | Strong ease-out |
| **Page intro that enters in parts** | opacity, translate from 8px below, and blur from 8px to 0 | 800ms per part. Words start 80ms apart, sections 100ms apart | cubic-bezier(0.25, 0.46, 0.45, 0.94), a soft ease-out |
| **Loading skeleton** | background-position of a gradient | 1.4s, repeating | linear |

Strong ease out means `cubic-bezier(0.23, 1, 0.32, 1)`.

For reduced motion, remove travel and scale, and keep the state clear.
