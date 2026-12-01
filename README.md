<div align="center">

# 📖 Curio

**One short, true story at a time — instead of a feed.**

A small desktop reader with 19 hand-picked 3-minute stories across four channels: wildlife, the cosmos, great thinkers, and old wisdom. No account, no feed, no notifications.

<sub>Python · PyQt6 · tested on Linux; plain PyQt6 code, so macOS and Windows should work too</sub>

</div>

---

## Why

When I wanted a five-minute break, I'd open a feed and lose half an hour. Curio is the opposite: open it, read one short story about something real (a black hole, an octopus, a Roman emperor's journal), learn one idea, close it.

## What's inside

| Channel | Key | Examples |
| :--- | :---: | :--- |
| 🦁 Wildlife | `1` | Cordyceps fungus, the mimic octopus, Jane Goodall at Gombe, leafcutter ants |
| 🌌 Cosmos | `2` | The Pale Blue Dot, stellar nucleosynthesis, Hawking radiation, dark matter |
| 💡 Thinkers | `3` | Feynman's flower, Einstein's "happiest thought", Leonardo's notebooks, Marie Curie |
| 🏛️ Wisdom | `4` | Marcus Aurelius, Seneca, the Voyager Golden Record, *Sapiens* |

Each story has a short read, a one-line takeaway, three quick facts, and a link to the original source.

## Keyboard

| Key | Action |
| :--- | :--- |
| `Space` / `→` / `R` | Next story |
| `←` | Previous story |
| `1`–`4` | Switch channel |
| `Esc` | Close |

## Install & run

```bash
git clone https://github.com/meet-the-1337/curio-reader.git
cd curio-reader
uv venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
uv pip install -r requirements.txt
python main.py
```

Plain `python -m venv` + `pip install -r requirements.txt` works too if you don't use [uv](https://github.com/astral-sh/uv). Needs Python 3.10+.

On Linux it prefers Wayland and falls back to X11 automatically.

## How it works

```
main.py              # starts the Qt app
ui.py                # reader window, channel tabs, shortcuts
fetcher.py           # serves stories per channel from the JSON file
cache.py             # downloads each story's image once, then reads it from disk
populate_stories.py  # the story text — edit this, then run it to rebuild the JSON
curated_stories.json # generated story data the app reads
```

Images are fetched from Wikimedia Commons the first time a story opens and cached in `~/.local/share/curio/images`. After that, Curio works offline.

## Adding a story

Add an entry to `populate_stories.py` (channel, title, content, image URL, takeaway, facts, source link), then run:

```bash
python populate_stories.py
```

## Sources and credits

- Each story summarises its topic and links to the matching Wikipedia article. Quotations are kept short, credited to the person who said or wrote them, and marked "attributed" where the original source is uncertain.
- The Marcus Aurelius passage uses George Long's public-domain translation; the Seneca line uses John W. Basore's translation.
- Images are loaded from [Wikimedia Commons](https://commons.wikimedia.org/) under their own licences (public domain, CC0, CC BY and CC BY-SA). Each file's author and licence are on its Commons page.
- The badges read "From the work of …" — the people named inspired the stories; none of them endorsed this app.

## License

Code: MIT — see [LICENSE](LICENSE).
