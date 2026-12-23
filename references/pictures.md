# Making the pictures

## Before you pay

Pictures cost money and thinking is free, so settle all of this in writing first.

1. **How does it really work?** Say in one line what goes in, what happens and what comes out. If the picture shows a before and an after, pair them: each messy thing going in has its own tidy thing coming out.
2. **Find the real object.** Look at three to six photos of it from different angles. Note its parts, where each one joins, how it stands and how people use it. A typewriter whose paper comes out of the wrong side looks wrong even to people who can't say why.
3. **Pick one photo as the reference**, for its angle as much as its shape. The best ones look from slightly above at three-quarters, so the object has depth. Wikimedia Commons has many free ones: choose CC0 or public domain, or use the person's own photo. Save it in `references/` with its source and licence. Use it for construction only, and make a new object, setting and light.
4. **Let the object stay itself.** The logo goes where a real maker would put it, on the surface it belongs to and at that surface's angle. Never flatten or redesign the object to face the logo to the camera.
5. **Write out every word in the scene.** Labels, pages, screens and speech bubbles all say something. Blank ones look unfinished.
6. **Plan three depths:** something close, the subject, and something behind it going soft.

Then spend in this order:

- **Draft** with `--models draft` and the reference photo. It is the same model at low quality, good enough to judge the idea, the angle and the words.
- **List every fault at once** using the checklist below, with the reference photo open beside the draft.
- **One final** with `--models gpt`: put the draft first in `refs`, set `style: no`, and write "Keep the same ... Change only these things: one ... two ...". If the draft has no faults, keep it and stop.

Reference images are part of the price: a draft with two of them cost $0.06 and a final $0.09. A logo reference works at 512 px. Leave out any reference that isn't doing a job.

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

Pass a clean PNG of the logo as a reference image, 512 to 1000 px, on plain white. SVG is not accepted; `python3 SKILL/logo_to_png.py logo.svg logo.png` makes one. Then:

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
- [ ] the object is built like the real one, compared side by side with the reference photo
- [ ] it could really work: moving parts have room to move, and things rest on what holds them up
- [ ] it has depth, and isn't a flat front view
- [ ] no blank labels, pages, screens or bubbles, and a stranger understands every word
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
| `draft` | $0.05 | the `gpt` model at low quality, for checking the idea before the final |
| `gpt` | $0.07 | boldest subjects, cleanest flat colour, accurate lettering and logos |
| `nano` | $0.06 | moody and realistic, softer colour |
| `seedream` | $0.04 | good detail, sometimes odd light |
| `muse` | $0.01 | good for trying out ideas cheaply |

Prices and model names change. If a model is refused, look it up on openrouter.ai/models and update `MODELS` in `make_pictures.py`.
