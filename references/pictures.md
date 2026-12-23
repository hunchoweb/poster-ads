# Making the pictures

## The prompts file

```markdown
## Style block

> Premium advertising poster photograph. One single subject, one single idea. One flat studio colour fills the
> whole background. Hard directional key light from the upper left, one long crisp shadow, fine film grain, rich
> contrast, realistic materials. The top 30 percent of the frame is completely empty plain background, kept clear
> for a headline. No watermark, no captions, and no text or logos other than the ones described.

## treadmill
ratio: 3:4
refs: brand/logo-mark.png

> A treadmill on a white museum plinth, buried in laundry ...  Background colour deep green #0F4A3C.
```

The style block is added to every prompt word for word, which is what makes a set look like a set. Rewrite it to match the person's inspiration.

## Writing a prompt

In this order: the subject and what it is doing, its materials, its place in the frame, where the logo sits, the camera, the background colour as a hex value, and the exact words allowed in the scene.

- **Give positions in percentages.** "The whole treadmill and its plinth sit between 32 and 95 percent of the height, nothing cut off." "Fills the lower two thirds" lets the model crop the bottom, and the bottom may be the joke.
- **Finish bodies.** A person cropped at the shoulders against an empty wall looks headless. Show the head, or let the frame edge do the cropping.
- **Describe the finished moment**, as if captioning a photo that exists.
- **Quote every word** that should appear, keep it under about five words, and say "the only text is ...". Long text belongs in the layout.
- **Leave the headline space empty in the prompt.** Text laid over a busy area cannot be rescued later.

## The logo in the scene

Pass a clean PNG of the logo as a reference image, 1000 px or more, on plain white. SVG is not accepted; `python3 SKILL/logo_to_png.py logo.svg logo.png` makes one. Then:

1. Point to it: "exactly the logo in image 1". References are numbered in the order of the `refs` line.
2. Describe its shape in words too: "a round badge with a tooth shape cut out of it, two short roots at the bottom". The words catch details the model skips in the picture.
3. Name the material and the size, 15 to 30 percent of the frame width so it survives a phone screen, and ask for it upright and facing the camera.
4. Compare the result with the real file at full size, edge by edge. Wrong twice? Ask for the object blank and place the real logo over it with `extra` in the layout.

## Changing a picture that is nearly right

List the picture first in `refs`, set `style: no`, and write: "Edit image 1. Keep the ... exactly as they are. Change only one thing: ...". It costs about the same as a new picture, but keeps what the person approved. Compare before and after, because edits can quietly alter other parts.

## One picture, several shapes

A picture made for one shape loses its edges in another. For a story, make a 9:16 version: list the approved picture in `refs`, set `ratio: 9:16` and `style: no`, and write "Edit image 1. Keep everything as it is and extend the plain background above and below." If you can't, cropping is only safe when the subject has room at the sides. Keep the top 270 px and the bottom 360 px of a 1920 px story free of words, because the app puts its own buttons there.

## Checklist, at full size

- [ ] the joke is visible without reading anything
- [ ] nothing important is cut off, and no body looks unfinished
- [ ] hands, fingers, eyes, limbs and the number of each are right
- [ ] every word in the scene is spelled correctly, and there are no extra words or pretend letters
- [ ] the logo matches the real one, and appears once
- [ ] the headline area is empty and even
- [ ] no other company's logo or product design
- [ ] nobody looks like a real, recognisable person
- [ ] it belongs with the rest of the set, but its colour is its own

## Choosing a model

Compare on one of the person's own ideas, since results depend on the subject. What a first comparison in December 2026 showed, on one picture each:

| Short name | About, per 2K picture | Notes |
|---|---|---|
| `gpt` | $0.07 | boldest subjects, cleanest flat colour, accurate lettering and logos |
| `nano` | $0.06 | moody and realistic, softer colour |
| `seedream` | $0.04 | good detail, sometimes odd light |
| `muse` | $0.01 | good for trying out ideas cheaply |

Prices and model names change. If a model is refused, look it up on openrouter.ai/models and update `MODELS` in `make_pictures.py`.
