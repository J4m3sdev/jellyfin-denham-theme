# Assets and provenance

Everything in `theme/` comes from one of these sources. Derived values are flagged so nobody mistakes them for brand-spec values.

## Colors (Denham Labs Brand Guidelines v3)
| Token | Value | Source |
|---|---|---|
| `--dl-ink` | `#0A0A0A` | Brand color, Ink |
| `--dl-ivory` | `#F4F1EA` | Brand color, Ivory |
| `--dl-navy` | brand Navy | Brand color. Used for under 5% of any screen and never as a logo color or large fill, per the guidelines |
| `--dl-tint` | `#7896D2` | Brand tint for use on Ink (links, progress, indicators) |
| `--dl-stone` | `#5E5B55` | Brand color, Stone. Decorative only: it is 2.93:1 on Ink and fails text contrast |
| `--dl-muted` | `#A39E94` | **Derived** (a lighter Stone, 7.42:1 on Ink) so secondary text passes contrast |
| `--dl-surface`, `--dl-surface-2`, `--dl-hover`, `--dl-rule` | derived | **Derived**: Ivory at low alpha over Ink. Not in the brand spec |
| status colors (errors, warnings) | derived | **Derived**, kept muted. Not in the brand spec; open for a decision |

## Fonts
- **Sora** (variable, latin subset), SIL OFL 1.1, licence in `theme/fonts/OFL-Sora.txt`. Brand display and UI face.
- **JetBrains Mono** (variable, latin subset), SIL OFL 1.1, licence in `theme/fonts/OFL-JetBrainsMono.txt`. Brand mono face.

## Logos and icons (official files, not redrawn)
- `denham-labs-horizontal-white.svg`: official horizontal lockup, white, for headers, nav and sign-in.
- `denham-labs-icon-dark.svg`: official D_ icon, dark version (on dark fields).
- `loader-d.svg`, `loader-cursor.svg`: the official D_ icon paths from the brand pack, split into the D and the cursor so the CSS can animate them to the animated-icon spec in Guidelines v3 (9 frames, 4.45 s, looping). Paths are unchanged.
- `favicon-*.png`, `favicon.ico`, `apple-touch-icon-180.png`: exported from the official icon.

## Key art (`theme/img/*.webp`)
Six Denham Labs brand stills (Apollo, Athena, Atlas, Nike, Prometheus, Thinker), downscaled to about 1920 px and compressed to WebP. `tools/make_art.py` smooths banding in the dark halos of the stills (a mild blur of the dark areas plus dither). It changes no composition. Three are used by `denham.css`: Prometheus (sign-in background, details when a title has no backdrop), Athena (Media Bar hero when a title has no backdrop) and Thinker (Home background). **Apollo, Atlas and Nike are reserved** for later per-section art and are not referenced by `denham.css` yet.

## Not included
No Jellyfin artwork, no film posters or stills, and no third-party plugin code. The Media Bar section only restyles that plugin's own markup.
