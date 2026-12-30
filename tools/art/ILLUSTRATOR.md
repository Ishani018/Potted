# Potted: illustrator guide

Flat 2D, hand-drawn, warm storybook look. Every picture is drawn by code, built the way the object is built, one layer at a time.

## Order of work (never skip a step)
1. **Empty first.** Decide where nothing happens. At least a third of a room stays quiet: plain wall, floor, sky.
2. **Three values.** Block the picture in dark, middle and light only. Shrink it to 200 px wide in grey. What the player touches must stand out; if it doesn't, fix this before adding detail.
3. **Silhouette.** Fill the object solid black. You should still know what it is. One big shape, two or three medium, a few small. Never many equal small ones.
4. **Colour.** Shadow, body and light tone for each material, all from the same warm light (upper right). Shadows fall to the left and are warm brown, never grey or black.
5. **Line.** Three weights: heavy round the whole object, middle where parts meet, thin and tinted (a darker version of the fill) inside. Things far away have no line.
6. **Detail last, and only at the focus.** One or two finished spots per object. Everything else is suggested.

## Plants
- Groups, not leaves: 3 to 5 clumps, each with one light side. A few whole leaves on the lit side and along the edge; the middle stays simple.
- Vary leaf size (big at the bottom, small at the tips), angle and overlap. No rows, no fish scales, no even spacing.
- Different plants need different habits: upright, bushy, arching, trailing. Tell them apart by outline alone.
- Leave gaps in trailing stems, so the wall shows through. Uneven lengths.
- Flowers face different ways and come in different sizes; one hero bloom, some half hidden, a bud or two.

## Rooms
- True perspective (`space.py`, metres). Nothing floats, pokes through, or lacks a side.
- Nothing painted in the background that looks usable but is not. Pots, cans and tools are separate objects.
- Far = lighter, softer, lower contrast. Near = deeper, clearer.
- Repeat a few things on purpose; do not scatter.

## The owner's rules
- Same look as the game's own pictures: warm, deep browns and greens (LAB about L 110-140, a 6-11, b 20-24). Not a bright kids' cartoon, not faded, no yellow AI cast.
- Not messy, not cluttered, nothing dirty, nothing that looks half finished or eaten away.
- Lines may wobble a little but must be solid.
- No 3D look, no realism, no clip art, cards or emojis, no wooden boards with borders for UI.
- Pots are loved as they are: do not change them.

## Check before calling it done
Look at it at phone size (844x390) and at full size. Ask: where does the eye go first? What can be removed? Does any patch turn into noise when shrunk? Compare side by side with the last version; keep the old one if the new one is not clearly better.

Read for this guide: gamineai.com (composition and readability), tips.clip-studio.com (depth through value), creativebloq.com (2D foliage; The Mermaid Mask environments), gamedeveloper.com (reducing visual confusion).
