# Changelog

## v0.1.3 (2026-12-10)
Fixes from a read-only review.

Fixed
- The active header tab is Ivory again with the tint underline; it was the same muted grey as the other tabs.
- TV layout: only the focused card gets the focus ring. Jellyfin marks every card with `show-focus` there, so all cards showed the ring at once.
- The keyboard focus background now sets only `background-color`, so it no longer resets other background properties (image, size, position) on a focused button.
- Card focus rings use only keyboard and remote focus selectors (`:focus-visible` and Jellyfin's TV focus), the same ones the focus scale uses. A keyboard-focused header tab label turns Ivory.
- Older TV browsers without `:focus-visible` keep the remote focus ring on cards and buttons (the focus rules no longer share one selector list).
- The active tab underline is a flat bar instead of a curved one.
- README pins `@v0.1.3`.

## v0.1.2 (2026-12-09)
Headings and cards, one consistent scale.

Changed
- Text under cards is left-aligned and flush with the image edge on every card type (home, library, details, search). The sign-in user tiles and the dashboard users grid stay centered.
- Card title 1rem / 600 and subtitle .875rem / 400 muted, now driven by tokens (`--dl-fs-card-title`, `--dl-fs-card-sub`, `--dl-lh-card`).
- Section titles use `--dl-fs-section` with a controlled gap to their row (`--dl-gap-title-cards`); the smaller title padding above it applies to Home only. Home rows are spaced closer together (`--dl-gap-section`); dashboard, settings and details keep the roomier gap.
- The cast-card border is replaced by the same hairline as every other card.
- Card art gets a 1px hairline (`--dl-edge`) so dark art no longer melts into Ink. It brightens on hover (`--dl-edge-hover`) and gives way to the focus ring on focus.
- When a card is hovered and focused at once, the focus look wins (the hover rules now sit above the focus rules). Focus ring and scale values are unchanged.

## v0.1.1 (2026-12-09)
Fixes from a read-only review (Gemini 4 Carbon via Antigravity, each item checked against the source and the 10.11.11 web bundle), plus polish after the first live install.

Fixed
- Focus rings now actually show on buttons, icon buttons, list items, cards and Play/Resume. Stock 10.11.11 sets `outline: none !important` on those elements, which silently removed the v0.1.0 ring.
- Sign-in card no longer overflows narrow phones (`box-sizing: border-box`, responsive side padding).
- Toggle switches show ON in the tint again, both legacy and MUI (the forced track color hid the checked state).
- Multi-select toolbar icons stay Ink on the Ivory panel when hovered or focused.
- Play / Resume stays solid Ivory with an Ink icon on TV and keyboard focus.
- All `:has()` rules (sign-in art, details scrim, banner handling) sit in `@supports selector(:has(*))`, so older TV web views get the stock layout instead of a half-themed one (and no doubled logo).
- Header and tabs row get near-solid Ink when not over a backdrop; the video player header keeps its gradient.
- Live TV guide: secondary text on a focused cell is Ink (was 2.35:1).
- Dashboard primary buttons keep Ivory/white on hover and focus instead of stock blue.
- Player: buffered range visible on the seek bar, Firefox thumb styled, slider focus ring, skip button stays solid on focus.
- Cards whose image button takes focus get the focus ring (`:has()`, in `@supports`).

Polish
- Tiles without art (Live TV, empty libraries) use the brand gradients instead of a flat Navy fill (Guidelines v3 p5: Navy is a gradient stop only).
- Home rows: more space between sections, larger card titles, focused card scales to 1.04 with a 3px offset ring (as in the mockup and TV launcher).
- Header buttons are round hairline buttons, as in the mockup, with hover and focus states (not in the video player; the avatar keeps its image sizing).
- Sora set explicitly on headings, tabs, nav and card titles.
- Reduced motion also keeps focused cards from scaling, and stops the small progress ring, backdrop fades and the Media Bar slides.
- Removed selectors that do not exist in 10.11.11.

## v0.1.0 (2026-12-09)
First release.
