# Denham Labs theme for Jellyfin

A dark, token-driven theme for the Jellyfin web client, in the Denham Labs brand: Ink and Ivory, Sora and JetBrains Mono, one tint of blue for links and progress. It is pure CSS, with no plugin and no JavaScript. Tested on **Jellyfin 10.11.11**.

| Sign in | Details (item's own backdrop) | Loading |
|---|---|---|
| ![login](docs/screenshots/login.png) | ![details](docs/screenshots/details.png) | ![loading](docs/screenshots/loading.gif) |

What it styles: home and library cards, header and drawer, **details page with the item's own Backdrop image full-bleed under an Ink scrim**, player controls, sign-in (horizontal wordmark), a branded loader (the animated D_ icon), dialogs, menus and forms. If a title has no backdrop, the page falls back to a brand still. A Media Bar skin is included but inert until that plugin is installed.

Native apps (Android TV, iOS, etc.) ignore web CSS. This themes the web client only.

## Install

Dashboard, then **General**, then **Custom CSS code**. Paste:

```css
@import url("https://cdn.jsdelivr.net/gh/J4m3sdev/jellyfin-denham-theme@v0.1.0/theme/denham.css");
/* Optional fallback, see fallback/inline-fallback.css */
```

`@import` has to be the first line. Paste the contents of [`fallback/inline-fallback.css`](fallback/inline-fallback.css) under it, so the page still opens in Ink and Ivory if the CDN is slow or down. Save, then hard-refresh the browser (Ctrl or Cmd + Shift + R).

Pin the version in the URL (`@v0.1.0`). Don't use `@latest` or `@main`, because the CDN caches branches and a change could land before you have tested it.

Optional: for sign-in, set **Dashboard > General > Login disclaimer** to your own one-liner. The theme styles it in mono under the form.

### Backdrops

Nothing to configure. The theme works whether **Settings > Display > Backdrops** is on or off. Details pages show the item's backdrop at 1000 px wide or more. Episodes and seasons use the series backdrop. Below 1000 px Jellyfin draws no backdrop, so the brand still shows.

## Rollback

1. Dashboard > General > Custom CSS code: delete the theme lines (or paste back what you had before and save). The page returns to stock Jellyfin.
2. Hard-refresh the browser.
3. If a bad CSS save ever stops the UI from loading, open the user menu and Display, turn on "Disable custom CSS" for yourself, then fix it in the dashboard.

## Hosting trade-off

This repository is public so the CDN can serve it with no login. That means the CSS, fonts and artwork are public. Nothing private is in here: no hostnames, addresses or keys. If you would rather self-host, copy `theme/` to any static host that sends `Access-Control-Allow-Origin: *` (fonts need it), and point the `@import` at it. Relative paths inside `denham.css` resolve against the CSS file's own location.

## Layout

```
src/            numbered section files, edited by hand (tokens, fonts, base, header, cards, library, details, player, login, loading, media bar, dialogs)
theme/          GENERATED denham.css plus fonts/ and img/ (this is what gets served)
fallback/       small inline fallback block
tools/          build.py (src -> theme/denham.css), plus test helpers
docs/           screenshots and selector notes
ASSETS.md       where every color, font, logo and image came from
```

Rebuild after editing `src/`: `python3 tools/build.py`. Never edit `theme/denham.css` by hand.

## Testing

The screenshots come from a throwaway local Jellyfin 10.11.11 with generated sample media: `tools/shots.py` (set `JF_PASS` and `JF_IDS`, see its header). `tools/backdrops_setting_check.py` toggles Display > Backdrops and confirms the details page looks the same either way. Placeholder posters and backdrops are generated, not from real films.

## Motion

The loader respects `prefers-reduced-motion`: a still D_ and a still arc, no animation.

## Licenses

Sora and JetBrains Mono are under the SIL Open Font License (texts in `theme/fonts/`). The Denham Labs name, logos and artwork are Denham Labs property and are included only so this theme renders. See [ASSETS.md](ASSETS.md).
