# Changelog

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
