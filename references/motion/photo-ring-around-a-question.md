# Photo ring around a question

![Small photos form a ring around a centered question, then spread outward and fade](photo-ring-around-a-question.gif)

**Source or asset**  
Local GIF: [photo-ring-around-a-question.gif](photo-ring-around-a-question.gif). It was rebuilt from captured frames at 10 frames per second, with an extra one second hold at the end, so it is less smooth than the original.  
Website: opportunity.waltonfamilyfoundation.org. Recording: Details.so, on [Pinterest](https://www.pinterest.com/pin/1107181889680030007/), dated 01.12.2026. The recording is about 7 seconds long.

**Vu's reaction**  
Saved as a motion reference. No comment yet on which part he likes.

## What moves

Times come from the recording. They depend on how fast the person scrolled.

| Time | What you see |
| --- | --- |
| 0.0 to 0.7s | Photos from the section above scroll away. The intro line moves up and stops in the upper middle of the screen. |
| 0.8 to 4.3s | 15 photos and color blocks appear one by one, clockwise. Each one fades in while growing to full size. |
| 0.8 to 4.8s | The whole ring turns clockwise at the same time. It starts fast and slows to a stop. |
| 1.3 to 1.6s | The intro line fades out. |
| 2.1 to 2.4s | The question appears line by line from behind a mask. The small [02] label follows at about 2.6s. |
| 4.7 to 5.0s | The full ring holds still. |
| 5.0 to 5.2s | The background changes from off white to warm cream. |
| 5.1 to 5.7s | The ring spreads outward and the photos fade. The question stays still. |
| 5.7 to 6.1s | The question moves up and fades. |
| 6.1 to 6.8s | A paragraph rises and fades in, one line at a time. |

## Why it may work

This is Claude's reading, not Vu's feedback.

- **Two motions run together.** Each new photo appears one step ahead of the last, while the whole ring turns. A row of simple fades becomes one continuous sweep.
- **The question stays still.** From the moment it appears until the ring is gone, it is the only fixed thing in the middle, so the eye has a place to rest.
- **The ring grows faster than the photos.** On exit the circle reaches nearly twice its size while each photo grows by about a third. It reads as the photos moving apart, more than the camera zooming in.

**Next test**  
Build it once with the ring turning and once without. If the version without the turn feels just as connected, the first idea above is wrong. The effect may also fail when the center text is long, because it would touch the ring.

## Prompt for building it in code

For Claude, Cursor or v0. Not tested yet.

```text
Build a pinned, scroll scrubbed section with GSAP ScrollTrigger.
Pin for about 500vh, scrub: 1. Percentages below are scroll progress.

LOOK
Warm off white background (#F7F4EF) with faint paper grain.
Editorial serif, near black text. Lots of empty space.
Centered question: "What does opportunity mean today?"
with "opportunity" in italic. Small [02] label above it.

RING
15 small photos and flat color blocks on an invisible circle
around the question. Radius is about 23% of viewport width.
Mixed sizes, 2% to 7% of viewport width. Uneven gaps, a few
overlaps. Sharp corners, no shadow. Photos always stay upright.

TIMELINE
0 to 10%: a short intro line scrolls up and stops in the upper
middle of the screen.

11 to 62%: photos enter one at a time, clockwise.
Each fades in and scales 0.3 to 1 in place, power2.out.
The first enters at 4 o'clock.

11 to 68%, at the same time: the whole ring rotates 165deg
clockwise with power2.out, so it starts fast and settles gently.

19 to 23%: the intro line fades out.

30 to 34%: the question reveals line by line, each line
rising from behind a mask. The [02] label fades in at 38%.

68 to 72%: hold the full ring still.

72 to 75%: background shifts to warmer cream (#F2EADD).

73 to 81%: ring radius grows to 1.9x, photos scale only to 1.35x
and fade to 0. Use power2.in for position and scale.
The question does not move.

82 to 87%: the question moves up 25vh and fades out.

87 to 100%: a left aligned serif paragraph enters line by line,
each line rising 40px and fading in. The last line is
italic and grey.

RULES
Fully reversible on scroll up. Animate only transform and opacity,
except the background color. Position photos with polar
coordinates: x = cos(angle) * radius, y = sin(angle) * radius.
Use placeholder images. For reduced motion, show the full ring
with no rotation. On mobile, use 9 photos and a tall oval ring.
```

## Prompt for AI video

For Runway, Kling or Veo. Not tested yet. Add the question text afterward, because video tools often misspell words.

```text
Static front view of a minimal editorial web page, warm off white
paper texture. Small rectangular photos appear one by one,
clockwise, forming a loose ring around an empty center. The ring
slowly turns clockwise and eases to a stop, every photo staying
upright. Brief hold. The background warms to cream as the photos
drift outward past the frame edges and fade away. Calm, precise,
smooth easing. No camera movement, no text. 7 seconds.
```

## Limits

Timing was read from the recording. Colors, sizes, rotation and easing are estimates from the frames, not values from the site's code. The mobile and reduced motion rules are additions and do not appear in the reference.
