# Poster Ads

A skill for Claude that makes funny, scroll-stopping poster ads for any brand: one absurd picture, one calm headline.

![Three sample posters: a treadmill covered in laundry on a museum plinth, "Purchased January."; a smoking laptop on a bag of frozen peas, "Running smoothly."; a cracked glass crash helmet, "It was the cheapest quote."](examples/banner.jpg)

The brands above are made up. Each picture cost about $0.07 to make, and [each poster is taken apart here](examples/README.md): the pain, the joke, the headline and the full prompt.

## How it works

1. **Brief.** You say what the brand does and send your logo, colours and a few designs you like.
2. **Ideas.** Claude turns the pain your customers complain about into a picture joke, and shows you a table of ideas. This is free.
3. **You approve.** Nothing is spent before you say yes.
4. **References.** Claude looks up photos of the real object first, so a bicycle is built like a bicycle, and plans every word and angle before paying.
5. **One picture.** An image model draws a rough draft, Claude lists what's wrong, and one final version fixes it. You see it finished before any others are made.
6. **Posters.** Headlines go on top as real text, so they stay sharp and spelled right. The skill checks contrast, size and margins, then exports PNGs for feed, poster, square or story.

It also works on a dull content calendar: ask it which posts to keep, fix or remake.

## Install

**Claude Code:** run this, then start a new session.

```bash
git clone https://github.com/hunchoweb/poster-ads.git ~/.claude/skills/poster-ads
```

To update it later:

```bash
git -C ~/.claude/skills/poster-ads pull
```

**Claude app:** download `poster-ads.skill` from the [latest release](https://github.com/hunchoweb/poster-ads/releases/latest) and add it where you manage your skills.

## What you need

- **Python 3** and **Chrome, Chromium or Edge**, to export the posters. There is nothing else to install.
- **An OpenRouter account with a little credit**, to make the pictures. $5 goes a long way. Claude walks you through it, and the key stays on your computer.
- **No account?** Ask for the prompts instead, paste them into any image app, and bring the pictures back.

Tested on a Mac. The Windows and Linux steps are written but not yet tested, so please open an issue if something breaks.

## Try it

> Make me 4 funny poster ads for my dental clinic. People only come when it already hurts. Our logo is attached. Show me the ideas before you spend anything.

> Here is my content calendar. Which posts are boring, and how would you remake them?

> I already made this picture. Put "Running smoothly." on it and give me a feed post and a story.

## What's inside

| Path | What it is |
|---|---|
| `SKILL.md` | The steps Claude follows |
| `references/ideas.md` | How to find the joke, test it, and hide the logo in the scene |
| `references/pictures.md` | How to write picture prompts, and the quality checklist |
| `references/openrouter-setup.md` | Setting up the account and key safely |
| `scripts/` | Makes pictures with a spending cap, sets headlines, converts logos |
| `examples/` | The posters above taken apart, with their prompts and layouts, so you or your agent can see how each idea works |

## Before you run paid ads

Look at every picture at full size, only claim what is true, and leave out other companies' logos and real people's faces.

## Credits

Grew out of *Flyer Carousel* by Koladele Olaitan ([@publikphigor](https://x.com/publikphigor), [publikphigor.com/gift](https://publikphigor.com/gift)), which is free to use, share and change.

[MIT licence](LICENSE). If it makes you something good, star the repo and share what you made.
