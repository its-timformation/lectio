# Bible, by Honest (formerly Lectio)

A single-page PWA Bible reader inspired by the Alabaster Bible aesthetic.
Live at: **bible.honest-resources.com**
GitHub: **github.com/its-timformation/lectio**

## Related projects

| Project | Repo | Purpose |
|---------|------|---------|
| **Lectio** (this project) | `its-timformation/lectio` | Clean, minimal Bible reader |
| **Study Bible** | `its-timformation/study-bible` | Forked from Lectio v1.7.0 — study tools, commentary, cross-references |

Study Bible was forked from Lectio at v1.7.0 (June 2026). The two projects now evolve independently. **Do not merge changes between them without explicit instruction.**

When working on Lectio, do not reference or import anything from Study Bible. When working on Study Bible, same rule applies.

---

## Project structure

```
index.html     — The app: HTML, CSS and JS in one file.
text/          — World English Bible, web1.json to web9.json (public domain).
fonts/         — Self-hosted fonts. Nothing comes from Google Fonts.
sw.js          — Service worker. Keeps the app, text and fonts for offline use.
manifest.json  — Web app manifest (name "Bible", icons).
icon.svg, icon-*.png, apple-touch-icon.png, favicon.ico, favicon-48.png — The page and ribbon icon.
                 If it changes, raise ?v= in index.html and manifest.json, or browsers keep the old one.
splash/        — iPhone and iPad loading screens, drawn by scripts/splash-screens.py. Android's comes from manifest.json.
deploy.sh      — One-command deploy script.
```

## How it fits together (version 2)

The product is called **Bible**, by Honest. Keep it quiet and simple: one page, one bar, one panel.

| Part of index.html | What it does |
|---|---|
| `CONFIG` | The ESV and API.Bible keys. Must stay at the top of the script. Never print them |
| "first run of version 2" | Copies `lectio-*` saves and settings into `bible-*`, once. Never changes `lectio-*` |
| "translations" | `need(place, translation)` fetches a chapter and turns it into blocks |
| `esvBlocks`, `abBlocks`, `lend` | Turn ESV text, API.Bible HTML and plain verse lists into blocks |
| `drawn`, `fill`, `wake` | Draw the three pages (before, now, after) |
| `V = {...}` | Every panel: chapters, books, search, menu, saved, notes, share, compare, trans, aids, plans |
| `suit()`, `.wide` | Computers and tablets held sideways (960px and up, wider than tall): side panel, verse options beside the verse. Everything else gets the phone layout |
| `look4()`, `run4()`, `TOPICS` | Search. The World English Bible is searched here; ESV and API.Bible use their own search |
| `L`, `read()`, `deck()` | Listening, with the device's own voices |
| `mine()`, `pair()`, `nameT()`, `#tm` | The translation button in the bar. Lists starred translations, then recent ones (`bible-used`). Exactly two starred: one tap swaps them |
| `getWords()`, `placesOf()`, `away()` | The quiet line into Worship Words, from its public list `texts.json` (`bible-words`, once a day) |
| `rise()`, `hold()`, `pull()`, `loose()`, `still()` | Moving the panel on phones. Only ever by transform: laid out once at its tallest, slid, then given its real height when it stops. Never animate its height |
| `countIt()` | Honest Analytics: counts a chapter once it's been open 2 seconds. Only on the live address. `?honest-dont-count=1` leaves a browser out |
| `askKeep()`, `canKeep()`, `#keep` | The install prompt. From the second day, at the end of a chapter, once a visit. Not now = 60 days, twice = never (`bible-keep`, `bible-days`). iPhone gets steps, as it has no install box, and its Home Screen app has its own storage |
| `due()`, `ticks()` | Reading plans, ticked off by hand: `bible-plans` = `{plan: {s: start day, n: days done}}` |
| `out1()`, `in1()` | Back up to a file, and bring one back. Restoring only adds |
| `style()` | Applies theme, size, font and layout |

A block is `[kind, verse, words, verse, words…]`. Kind 0 is a paragraph, 1 a line of poetry, 2 a line after a gap, 3 a heading.

Translation codes: `web` is built in, `ba:` is bible-api.com, `esv:esv` is Crossway, `ab:<id>` is API.Bible.

Saved passages: `bible-saves` = `[{b, c, v:[verses], h:colour, n:note, t:time, l:translation, x:words}]`. Verses chosen together are one save.

The sign-off is "Built by Honest" in plain words with the external-link arrow after it, never the brushed logo (Tim, 23 Dec 2026).

Look: DM Sans for headings and controls, Source Serif 4 (light) for reading, and the name "Bible" in the logo is DM Sans drawn as outlines (`scripts/brand-name.py`), like every Honest product (Tim, 1 Jan 2027). The bar and panels are frosted glass with a very faint edge. Lora, Georgia and Lexend are reading choices in Display.

States (Tim's pattern for every Honest product, 23 Dec 2026): hover is a 1.5px ink outline inside the shape, pressed adds a light fill, keyboard focus is a 2px ink ring 2px outside. Rows in lists and menus get a soft fill instead of the outline. Nothing grows or shrinks. Verses keep a faint tint on hover.

Links that leave for another Honest product (Tim, 24 Dec 2026): quiet, but never like a link inside Bible. The other product's mark and name, the outward arrow, a new tab, and what it is ("Call to worship, Psalm 95:1–7 in Worship Words"), never just "text".

Wording: the same words as the other Honest products. The list is in the Honest Project, `claude/brand/shared-wording.md` (Tim, 1 Jan 2027). Plain British English, sentence case, and say a thing once.

Good to know:
- One-chapter books must be asked for by name (ESV) or verse range (bible-api.com), or only verse 1 comes back.
- The Message groups verses (1–2). `ks.r` and `ks.s` hold which.
- API.Bible translations (NIV, NLT, The Message): chapters opened lately are kept on the device (`lateCh`, `stow()`, `recall()`, saved as `bible-late`) for reading offline. Their limits: under 500 verses for each translation, gone after 14 days. Don't raise these without API.Bible's written yes, and never put this text in the backup file. Every other translation is kept in memory only, because of their licences. Claude must not read ESV text (Crossway bars AI systems).
- The keys are locked to bible.honest-resources.com, so ESV and NIV only work on the live address.

**Release a change:** raise `VERSION` and `RELEASED` near the top of the script (they fill `appVersion` and `appDate`), and `APP` in `sw.js`. Change `KEEP` only when `text/` or `fonts/` changes.

## Deploying

```bash
./deploy.sh "v1.x.x — description of change"
```

Cloudflare Pages auto-deploys on push. Live within ~30 seconds.

## API keys

Already baked into `CONFIG` at the top of `index.html`:
- `esvKey` — from api.esv.org
- `apiBibleKey` — from scripture.api.bible (rest.api.bible endpoint)

Keys are domain-locked to `bible.honest-resources.com`. Do not share the file publicly with keys visible.

## DO NOT break

- `CONFIG` block must stay at the top of the `<script>` tag
- `sw.js` must be at root `/sw.js`
- `manifest.json` must be at `/manifest.json`
- `icon.svg` must be at `/icon.svg`
- `lectio-*` entries in localStorage: read them, never rename or delete them

## Versioning

Lectio uses semantic versioning: `MAJOR.MINOR.PATCH`

Current version: **2.4.4**

### Rules
- **PATCH** — bug fixes, tweaks, small visual changes → `1.7.0` → `1.7.1`
- **MINOR** — new features, new UI components → `1.7.x` → `1.8.0`
- **MAJOR** — full redesign or structural overhaul → `1.x.x` → `2.0.0`

### Where to update
`VERSION` and `RELEASED` near the top of the script in `index.html`, and `APP` in `sw.js`.

### History
| Version | What changed |
|---------|-------------|
| 1.0.0 | Initial build — single HTML file, WEB/KJV translations |
| 1.1.0 | ESV + API.Bible keys, compare mode, formatting toggles |
| 1.2.0 | PWA, mobile overhaul, verse actions, bookmarks, highlights |
| 1.3.0 | Translation pill, compare modal redesign, Cloudflare migration, versioning |
| 1.4.0 | Translation picker modal — same style as compare picker |
| 1.4.1 | Picker selected state (left bar), abbreviation overflow fix |
| 1.4.2 | Pill height parity, verse reference in action bar |
| 1.4.3 | Consecutive run grouping in references, arrows removed from pills |
| 1.4.4 | Fixed pill height using explicit height + line-height:1 |
| 1.4.5 | Smaller app icon letter |
| 1.5.0 | Two-row action bar, settings footer close (mobile), search + copy fixes |
| 1.6.0 | Search redesign: filters, keyword highlight, pagination, settings close fix |
| 1.7.0 | Full search overhaul: thematic expansion, book filters, infinite scroll, recent searches, reference detection |
| 2.0.0 | Rebuilt from the prototype: swipe between chapters, side panel on computers, passages saved together, notes, player, new search, compare, plans ticked by hand, backup, picture sharing, offline text, new name and logo |
| 2.0.1 | "Built by Honest" in plain words with the arrow |
| 2.0.2 | On computers, clicking the page closes an open panel |
| 2.0.3 | Hover, pressed and focus states in Tim's pattern for every Honest product; more space around the chapter name |
| 2.1.0 | Translation button in the bottom bar, in place of the one by the title |
| 2.1.1 | "Next chapter" button says what it is; pointing at a verse tints all of it; more space in the verse options; rows get a soft fill on hover |
| 2.2.0 | A quiet line under a chapter when Worship Words has a text from it |
| 2.2.1 | Page views counted with Honest Analytics: no cookies, nothing about the reader |
| 2.3.0 | A quiet prompt to install Bible, and a row for it in the Menu |
| 2.4.0 | Chapters opened lately in the NIV, NLT and The Message can be read offline |
| 2.4.1 | The new icon in every browser tab: favicon.ico and a PNG added, and new icon addresses so browsers drop the old one |
| 2.4.2 | Reading plans from the old app start at day 1, not part way through; Start again button |
| 2.4.3 | The panel glides with your finger; loading screens like Church Hub's and Service Kit's |
| 2.4.4 | The name in DM Sans, and the Built by Honest line, both matching every Honest product |

### Always tell the user
Before handing over an updated file, end with the deploy command:
```bash
./deploy.sh "vX.Y.Z — description"
```
