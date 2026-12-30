# uflosc – brand kit

Every falkOSS project has its own name, logo, colours and look; falkOSS appears only as publisher.

## The design

- **Mark – a U of folded iron.** One heavy band, bent four times like a horseshoe, closes around everything like a hand. U
  as in "you": it is your own cloud. At the bottom sit two servers with their lights on: the hardware itself, on which
  uflosc can be the system. Above them stand virtual machines and containers of different sizes – a relative of the
  signs of container software, only that the boxes are held here and not carried. The folds are gaps, so any background
  shows through.
- **Small mark (16–48 px):** the band without folds, two virtual machines, no lights – also the favicon.
- **Colours:** night `#0B0F1A`, paper `#E6EDF3` for band and text, steel blue `#465680` for the hardware and window light
  `#FFD494` as the one accent. On light grounds band and text are ink `#14202B` and the virtual machines amber
  `#E5A03A`; the accent as text or line there is `#A8650A` (4.6 : 1 on white).
- **Wordmark:** Tomorrow SemiBold (`fonts/`, SIL OFL 1.1) as outlines, always lowercase.
- **Claim:** One way to run every machine and every cloud.

Everything here is generated: edit `generate.py` (the drawing) – `brandkit.py` (the export) stays as it is – then run
`python3 generate.py` (needs `rsvg-convert` from Homebrew `librsvg` and `fontTools`: `pip install fonttools`). It writes
`svg/`, `png/` and `web/`.

| Use | File |
|---|---|
| GitHub organisation avatar | `png/social/github-avatar-500.png` |
| GitHub social preview, link previews | `png/social/uflosc-social-1280x640.png` |
| Website head (copy to the website) | `web/` – favicon.svg (follows light/dark), favicon.ico, apple-touch-icon.png, icon-192/512.png, social.png, site.webmanifest |
| Headers, documents, profile | `svg/uflosc-lockup-on-dark.svg`, `-on-light.svg` (PNG: `png/lockup/`) |
| Wordmark alone | `svg/uflosc-wordmark-on-dark.svg`, `-on-light.svg` |
| Mark alone (transparent) | `svg/uflosc-mark-on-dark.svg`, `-on-light.svg`; one colour: `-black.svg`, `-white.svg` |
| App-like icon | `png/icon/` (rounded), `png/icon-square/` (edge to edge), `png/icon-small/` (16–48 px) |

## Where it is used

This repository is the brand's one source; the others carry copies of what they show and are updated by copying,
never edited there:

| Repository | Copies |
|---|---|
| `uflosc/website` | `web/`, the lockup and mark on dark (`assets/`) |
| `uflosc/.github` | the lockups in the organisation profile |
| `uflosc/whitepaper` | the lockup on light in `template/assets/` |
| `uflosc/uflosc` | `web/favicon.*` and the lockup on dark in `docs/assets/`; `web/favicon.svg` in the web app's `web/public/` (if there is one) |

## Rules

- One accent, straight edges; no glow, neon or gradients.
- The mark is never redrawn, recoloured or tilted; below 48 px use the small mark.
- The name is always lowercase. Fonts are never loaded from a font service.

## Licences and rights

| Files | Licence |
|---|---|
| `generate.py`, `brandkit.py`, this README | [MIT](LICENSES/MIT.txt) |
| the artwork: `svg/`, `png/`, `web/` | [CC BY-ND 4.0](LICENSES/CC-BY-ND-4.0.txt) |
| the font: `fonts/` | [SIL OFL 1.1](LICENSES/OFL-1.1.txt) |

The artwork may be copied and passed on – also in apps distributed through app stores and in other software – as it
is and naming falkOSS; changed versions may not be passed on. The licence covers the artwork's copyright, not the
name: uflosc's name and brand belong to falkOSS – Falcon Lake Open Source Software gUG (haftungsbeschränkt) i. G., the publisher of uflosc. They may be used to refer to uflosc,
not for other products or in a way that suggests endorsement. **OPEN**: trademark search and registration, and a
review of these terms by someone who knows the law.
