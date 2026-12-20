# Motion guide

Keep each action legible at 192 × 208 pixels. A neutral starting silhouette and a deliberate pause are more useful than extra props or visual effects.

| Row | Animation | Frames | Acting beat |
|---:|---|---:|---|
| 0 | Idle | 6 | Slow breath and an occasional blink |
| 1 | Run right | 8 | Lean, plant, exchange feet; opposite arm swing |
| 2 | Run left | 8 | Same gait facing left; do not mirror lettering |
| 3 | Wave | 4 | Notice the viewer, raise one hand, wave, return |
| 4 | Jump | 5 | Load, push, rise, land, settle |
| 5 | Failed | 8 | Pause, lower shoulders and ears, recover |
| 6 | Waiting | 6 | Offer one open hand, look up, then hold |
| 7 | Working | 6 | Eyes lead, hands move deliberately, then settle |
| 8 | Review | 6 | Hand at chin, pause, small nod |

A magnifying glass can make a fun bonus animation: hand raises lens, the eye visibly enlarges through it, a pause marks a discovery, and then the lens lowers. Only use it where the viewer can read the eye and the hand together. It is not a separate ChatGPT Pets event.

Review the animation at intended playback speed and at native pet size before release. Inspect the first and last frames together, keep unused cells transparent, verify left/right movement and check that eyes, ears, lettering, clothing, and props remain continuous. An atlas validator verifies layout, not acting quality. See the [OpenAI Hatch Pet row contract](https://github.com/openai/skills/blob/main/skills/.curated/hatch-pet/references/animation-rows.md).

## Transitions

For any-to-any transitions at clip boundaries, use one shared neutral render at the entry and exit of every clip. Preserve screen position, scale, facing, eye state, and empty hands. Plan the interior poses around that boundary, rather than cutting from a fully extended gesture to neutral. Test all ordered pairs and same-state loops. A matching boundary cannot prevent interruptions if the client switches before playback reaches the exit. The separate magnifier demo should establish where the prop comes from and put it away before returning to neutral.
