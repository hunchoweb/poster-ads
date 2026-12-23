---
name: poster-ads
description: Make funny, scroll-stopping single-picture poster ads and social posts for any brand - deadpan headline, one surreal photo, logo built into the scene - from idea to export-ready PNG, using image models through OpenRouter. Use when someone wants ads, flyers or social posts that make people stop and laugh; wants a parody-poster look; asks to redesign a dull content calendar or text-only posts; wants their logo used more creatively; or wants AI-generated pictures for a campaign, even if they never say "poster".
---

# Poster ads

One poster is one joke: a surreal photo of a pain people know, a calm headline that pretends nothing is wrong, and the brand as a prop in the scene. The picture shouts, so the words can whisper.

The work has one gate. Ideas are free and pictures cost the person money, so agree the ideas first.

Someone who already has a picture starts at step 5, after the checklist in [references/pictures.md](references/pictures.md). Run the scripts from the person's own folder, using the full path to this skill's `scripts/` folder, shown below as `SKILL/`.

## 1. Brief

Get these from what they have already sent. Ask first only if you can't name the pain without the answer; otherwise carry on and put your questions at the end of the storyboard.

- what the brand does, who buys it, and the everyday pain it removes
- logo file (SVG or large PNG), colours, font, website
- one to five designs they like. Study each: where the picture, headline and logo sit, how much is empty, how colour is used. "Like this" means the result looks related side by side.
- where it runs: feed 4:5, poster 3:4, story 9:16, square 1:1
- facts you may state. Every price, number and feature comes from them or their site.

If they have existing posts or a calendar, look at every design before judging any. Sort them into keep, fix and remake, with one reason each, and start with the ones not yet posted.

Done when you can say the pain in one plain sentence that a customer would say out loud.

## 2. Ideas

First open the three posters in [examples/README.md](examples/README.md), pictures included. Each one is taken apart: the pain, the joke, the headline and where a logo would go. That is the standard to reach. If the person isn't sure what this style means, show them those posters.

Then read [references/ideas.md](references/ideas.md) and write at least twice as many ideas as needed, then keep the best. It covers how to find the joke, how to test it, and where the logo goes.

Done when every kept idea passes the tests there.

## 3. Storyboard, then stop

Show a table: name, headline, what the picture shows, where the logo is, background colour (different for each poster), and the small text (strapline, web address, offer). Add the likely cost: the usual price from pictures.md, times one and a half, because some pictures need a second try. Offer a rough layout sketch in SVG or HTML, labelled as a sketch.

Then wait for a yes. If they already told you to go ahead and make them, treat that as the yes and keep the first batch small.

## 4. Pictures

If there is no OpenRouter key yet, follow [references/openrouter-setup.md](references/openrouter-setup.md). No key wanted? Give them the finished prompts to paste into any image app and carry on from the pictures they bring back.

**Plan on paper and find real photos before paying.** Follow "Before you pay" in [references/pictures.md](references/pictures.md): work out how the scene would really work, collect photos of the real object, and pass the best one to the model as a reference. Without a reference, models invent objects that look wrong to anyone who has used the real one.

**Make one picture first.** Draft it, list its faults, fix them all in one final version, add the headline and show it. Make the rest only after a yes, so a wrong direction costs one picture instead of a set.

Write the prompts file using [references/pictures.md](references/pictures.md), with [examples/prompts.md](examples/prompts.md) as a finished example, then:

```bash
python3 SKILL/make_pictures.py prompts.md --dry-run
python3 SKILL/make_pictures.py prompts.md --only NAME --models draft
python3 SKILL/make_pictures.py prompts.md --only NAME --models gpt,nano,seedream,muse
```

Compare models on one picture and let the person choose, then make the rest with that model. The script refuses any single run that could pass its spending cap, and logs what each picture cost in `pictures/log.csv`. The cap does not add up across runs, so report the running total from the log yourself.

Open every picture at full size and go through the checklist in pictures.md. A picture that fails gets a new prompt or an edit; the person sees only pictures you would run.

## 5. Posters

Words go on in the layout, where they stay sharp, spelled right and editable. Copy [assets/posters.example.json](assets/posters.example.json), fill it in ([examples/posters.json](examples/posters.json) has the settings of the three samples), then:

```bash
python3 SKILL/make_posters.py posters.json
```

It exports PNGs at double size and measures every line of text for contrast, size and margins. It checks the text only. Look at each poster yourself, at full size and at about 300 px wide, the size it has in a feed:

- **Who is the joke about?** When the headline speaks for the failure ("It was the cheapest quote."), the brand must clearly be the answer. A strapline that says what the brand does, or a one-line sign-off, settles it. A bare name above that headline makes the brand look like the cheap one.
- **Is the brand's name readable** somewhere, spelled as they spell it?
- **Is anything important touching an edge** after the crop?

Any line you add yourself, tell them, so they can veto it.

Done when the script reports no faults, those three questions have good answers, and the joke still lands at 300 px.

## 6. Hand over

Give what they asked for. For a full set, that is the PNGs, a short caption for each, what was spent, and which one you would run first and why. Before paid ads, point out anything that looks like another company's design or logo so they can decide.

---

Grew out of *Flyer Carousel* by Koladele Olaitan (@publikphigor, publikphigor.com/gift), which is free to use, share and change.
