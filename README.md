# Petri Dish

![Petri Dish cover](cover.png)

**30 seconds to create life.** Drag through glowing bacteria in a petri dish to link them. When time runs out, a Big Bang turns your links into a civilization, and the game tells you what you created: its culture, how it looks and sounds, and three memes from its people.

## Play

Open `index.html` in any modern browser. The whole game is one self-contained file: art, sounds and all 15 endings are built in, with no install and no server needed.

To publish it with GitHub Pages: go to **Settings → Pages**, pick **Deploy from a branch**, choose `main` and the root folder, and save. The game will be live at `https://<your-username>.github.io/petridish/`.

## How it works

1. Read what each gene stands for, then press **Play**.
2. Drag through the cells to link them. Lift your finger (or mouse button) to seal a strand.
3. After 30 seconds the Big Bang counts what you linked and shows the life you made.

**The one rule:** Dawkings makes your world bigger, but if more than a third of your cells are Dawkings, he takes over.

## The four genes

| Character | Gene | Quote |
| --- | --- | --- |
| Oort Cloud | The Dreamer Gene | "I have 47 genius ideas and a strong feeling someone's listening." |
| Michelangelo | The Perfection Gene | "Fun is scheduled for Thursday, 3:15 to 3:17." |
| Super Mommy | The Nurture Gene | "Love you. Proud of you. Why is your phone off?" |
| Dawkings | The Selfish Gene (villain) | "Sharing is caring. I don't care." |

## Endings

There are 15 cultures to discover: four pure worlds, three Dawkings takeovers, six pairings, Humans (a perfectly balanced mix) and A Rock (link nothing and see). The ending is picked from your two biggest genes, with Dawkings' takeover checked first.

## Project layout

| Path | What it is |
| --- | --- |
| `index.html` | The playable game, built and ready to open |
| `cover.png` | Cover art, 1920×1080 |
| `source/src.html` | The game's source, with a placeholder where the art goes |
| `source/assets/sprites.json` | The character art and backgrounds, encoded for embedding |
| `source/build.py` | Rebuilds `index.html` from the two files above |

To rebuild after editing the source:

```
cd source
python3 build.py
```

## Credits

- Characters: original bacteria art by the game's creator.
- Dish, sky and cover backgrounds: generated with Luma AI.
- Fonts: Manrope, Syne and Anton from Google Fonts.
- Sound: synthesized live in the browser with the Web Audio API.
