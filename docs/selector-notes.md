# Jellyfin 10.11.11 selector notes

Things learned the hard way while building against 10.11.11. Re-check them on upgrade.

## Backdrops
- On a details page the app calls `setBackdrops([item], null, detailsBanner)`. The image is drawn into `.backdropContainer > .backdropImage` (fixed, z-index -1) when "Details banner" is on (the default) **or** "Backdrops" is on, at 1000 px wide or more and not on mobile. URL form: `/Items/{id}/Images/Backdrop/0?tag=...&maxWidth=1920`.
- `.backgroundContainer.withBackdrop` is a fixed layer above that image. Stock Dark paints it `rgba(0,0,0,.86)`, and this theme uses it as the scrim (Ink gradient). `.backgroundContainer:not(.withBackdrop)` is the no-backdrop case, where the brand still shows.
- With "Backdrops" off the page gets `.noBackdropTransparency`, which paints `#101010` on `.detailPagePrimaryContainer` and `.detailPageSecondaryContainer`. The theme makes both transparent.
- Episodes and seasons fall back to the parent series backdrop.
- The 40vh `#itemBackdrop` strip only gets the banner image in the **mobile layout** (`html.layout-mobile`, phones and tablets at any width), where no page backdrop is drawn. The theme empties it only at 1000px+ and not in `layout-mobile`.
- Don't `display:none` the 40vh `.itemBackdrop` strip. `.detailRibbon` (margin-top -7.2em) and the poster (`top:-12.96em`) are positioned against it with negative offsets. Keep it as a transparent spacer.
- Scope details-only rules with `html:has(#itemDetailPage:not(.hide))` (Chrome 105+, Safari 15.4+, Firefox 121+). The page container is `#itemDetailPage` and the sign-in page is `#loginPage`.

## Sign-in
BRITTLE: the wrapper has no id, so the class chain below is copied from the 10.11.11 markup.
`#loginPage > .padded-left.padded-right.padded-bottom-page.margin-auto-y` wraps everything: `form.manualLoginForm`, and `.readOnlyContent` with `.btnQuick`, `.btnForgotPassword` and `.loginDisclaimerContainer > .loginDisclaimer`. The theme turns the whole wrapper into the card.

## Loading
- The spinner is `.docspinner.mdl-spinner`, created by JS, and gets `.mdlSpinnerActive` while shown. It has four `.mdl-spinner__layer-N` children plus circle-clippers. The theme reuses layer 1 as a sweeping ring and hides the rest.
- The boot splash (`.splashLogo`) lives inside `#reactRoot` and is replaced when React mounts, **before** Custom CSS arrives. Custom CSS cannot restyle it. Patching it needs File Transformation, which is out of scope for this slice.

## Misc
- Dialog corners: only floating dialogs are rounded. `.dialog-fullscreen` is always fullscreen, and `.dialog-fixedSize` / `.dialog-fullscreen-lowres` go fullscreen at max-width 80em or max-height 45em. These rules mirror stock and are brittle.
- Focus: `.show-focus` is Jellyfin's keyboard-mode class. The theme also styles `:focus-visible`.
- Custom CSS `@import` must come first. Relative `url()` inside the imported file resolves against that file.
- Cross-origin fonts need CORS. jsDelivr sends `Access-Control-Allow-Origin: *`.
- Stock Dark hard-codes the accent `#00a4dc` in many rules (submit button, selected drawer item, focused inputs, checkboxes, progress bars, tabs, indicators). Each is overridden in `src/`.
- Headless testing: after signing in, the SPA stays on `#/login` for a while, so navigate straight to `#/home.html`.
- Drawer: `h3.sidebarHeader`, `.navMenuOption`, `.navMenuOptionText`. Details buttons: `.mainDetailButtons .btnPlay`, `.btnMoreCommands`. There can be several `.btnMoreCommands`, and the first may be hidden.

## Added in v0.1.1 (checked against the 10.11.11 web bundle)
- Skip intro / outro is `button.skip-button` (an `emby-button`) inside `.skip-button-container`. `.skipIntro` and `.btnSkipSegment` do not exist.
- Legacy switch markup: `input.mdl-switch__input:checked + .mdl-switch__label + .mdl-switch__trackContainer > .mdl-switch__track / .mdl-switch__thumb`.
- Seek bar: `.mdl-slider-background-flex` is the whole track, `.mdl-slider-background-upper` the buffered range, `.mdl-slider-background-lower` the played part.
- The video player header is `.skinHeader.osdHeader` (also `.skinHeader-withBackground`); keep it a gradient.
- Removed as absent from 10.11.11: `.itemTagline`, `.sectionTitle-link`, `.navMenuDivider`, `.osdSliderBubble`, `.skipIntro`, `.btnSkipSegment`.
- Tiles without art (Live TV, empty libraries) use `.cardImageContainer.defaultCardBackground.defaultCardBackgroundN` with a `.cardImageIcon` material icon.

## Added in v0.1.2 (checked against the 10.11.11 web bundle)
- Text under a card (`.cardText`, `.cardText-first`, `.cardText-secondary`) is a direct child of `.cardBox`; `.cardFooter` only exists inside footer-panel cards (`.visualCardBox`, such as the sign-in user tiles).
- Stock marks centered text with `.cardTextCentered { text-align: center !important }`. The theme left-aligns it and re-centers it only for `#divUsers` (sign-in tiles) and `.localUsers` (dashboard users).
- There is no `.roundCard` class in 10.11.11, and no card has `border-radius: 50%`.
- Home sections are `.homeSectionsContainer .verticalSection`; their title is `.sectionTitleContainer.sectionTitleContainer-cards`. Details, search and similar pages use a bare `h2.sectionTitle.sectionTitle-cards` instead.
- Card hover and focus rules tie on specificity, so the hover block sits above the focus block in `src/30-home-cards.css` and focus wins by order.
