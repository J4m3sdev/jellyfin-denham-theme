# Denham Labs theme for Jellyfin

A dark, token-driven theme for the Jellyfin web client, in the Denham Labs brand: Ink and Ivory, Sora and JetBrains Mono, one tint of blue for links and progress. It is pure CSS, with no plugin and no JavaScript. Tested on **Jellyfin 10.11.11**.

| Sign in | Details (item's own backdrop) | Loading |
|---|---|---|
| ![login](docs/screenshots/login.png) | ![details](docs/screenshots/details.png) | ![loading](docs/screenshots/loading.gif) |

What it styles: home and library cards, header and drawer, **details page with the item's own Backdrop image full-bleed under an Ink scrim**, player controls, sign-in (horizontal wordmark), a branded loader (the animated D_ icon), dialogs, menus and forms. If a title has no backdrop, the page falls back to a brand still. Home gets a brand still behind its rows. An optional Media Bar hero skin is included; it does nothing until that plugin is installed.

Native apps (Android TV, iOS, etc.) ignore web CSS. This themes the web client only.

## Install

Dashboard, then **Branding**, then **Custom CSS code**. Paste:

```css
@import url("https://cdn.jsdelivr.net/gh/J4m3sdev/jellyfin-denham-theme@v0.2.1/theme/denham.css");
/* Optional fallback, see fallback/inline-fallback.css */
```

`@import` has to be the first line. Paste the contents of [`fallback/inline-fallback.css`](fallback/inline-fallback.css) under it, so the page still opens in Ink and Ivory if the CDN is slow or down. Save, then hard-refresh the browser (Ctrl or Cmd + Shift + R).

Pin the version in the URL (`@v0.2.1`). Don't use `@latest` or `@main`, because the CDN caches branches and a change could land before you have tested it.

Optional: for sign-in, set **Dashboard > Branding > Login disclaimer** to your own one-liner. The theme styles it in mono under the form.

### Media Bar (optional)

The theme works without it. To get a hero slideshow at the top of Home, styled to match:

1. On **Jellyfin 10.11.11**, add `https://www.iamparadox.dev/jellyfin/plugins/manifest.json` as a plugin repository (Dashboard > Plugins).
2. Install **File Transformation 3.0.3.0** and **Media Bar 3.0.2.0** from it.
3. Restart the server once.
4. In the Media Bar settings, set **Enable trailers** off (the settings gear on the hero itself calls it **Trailers**).

A title with no backdrop shows a brand still in the hero instead of an empty black panel.

### Backdrops

Nothing to configure. The theme works whether **Settings > Display > Backdrops** is on or off. Details pages show the item's backdrop at 1000 px wide or more. Episodes and seasons use the series backdrop. Below 1000 px Jellyfin draws no backdrop, so the brand still shows.

## Rollback

1. Dashboard > Branding > Custom CSS code: delete the theme lines (or paste back what you had before and save). The page returns to stock Jellyfin.
2. Hard-refresh the browser.
3. To turn the theme off for just one user (or if a bad CSS save makes the UI hard to use), sign in as that user and go to Settings > Display, turn on **"Disable server-provided custom CSS code"** and save. Then fix the CSS in Dashboard > Branding and turn the setting back off.

## Hosting trade-off

This repository is public so the CDN can serve it with no login. That means the CSS, fonts and artwork are public. Nothing private is in here: no hostnames, addresses or keys. If you would rather self-host, copy `theme/` to any static host that sends `Access-Control-Allow-Origin: *` (fonts need it), and point the `@import` at it. Relative paths inside `denham.css` resolve against the CSS file's own location.

## Layout

```
src/            numbered section files, edited by hand (tokens, fonts, base, header, cards, home art, library, details, player, login, loading, media bar, dialogs)
theme/          GENERATED denham.css plus fonts/ and img/ (this is what gets served)
fallback/       small inline fallback block
tools/          build.py (src -> theme/denham.css), plus test helpers
docs/           screenshots and selector notes
ASSETS.md       where every color, font, logo and image came from
```

Rebuild after editing `src/`: `python3 tools/build.py`. Never edit `theme/denham.css` by hand.
Then run `python3 tools/check_focus_visible.py`: it fails if a rule puts `:focus-visible` in the same selector list as other selectors (older TV browsers drop the whole rule).

## Testing

The screenshots come from a throwaway local Jellyfin 10.11.11 with generated sample media: `tools/shots.py` (set `JF_PASS` and `JF_IDS`, see its header). `tools/backdrops_setting_check.py` toggles Display > Backdrops and confirms the details page looks the same either way. Placeholder posters and backdrops are generated, not from real films.

## Motion

The loader respects `prefers-reduced-motion`: a still D_ and a still arc, no animation.

## License

- **Code, CSS and tools:** MIT, see [LICENSE](LICENSE).
- **Denham Labs name, logos and artwork** (everything in `theme/img/`): all rights reserved. They are not licensed for reuse and are included only so this theme renders.
- **Fonts:** Sora and JetBrains Mono are under the SIL Open Font License 1.1 (texts in `theme/fonts/`).

See [ASSETS.md](ASSETS.md) for where each asset came from.
