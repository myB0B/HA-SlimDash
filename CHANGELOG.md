# Changelog

All notable changes to SlimDash. The format follows [Keep a Changelog](https://keepachangelog.com/).
The detailed development log (measurements, decisions) is in `docs/changelog.md` of the repository.

## 0.8.73 - 0.8.117

### Added
- Simple styles of a card written in its `card_mod` / `uix` style: `font-size` (text only, heights unchanged), `padding`, `margin`, `border-radius`, `color`, `opacity`, `font-weight`, `text-align`, `letter-spacing`.
- `custom:mushroom-title-card`: title and subtitle (Jinja templates computed by Home Assistant), with alignment.
- `GET /api/dashboards`: JSON list of the published dashboards, for apps such as SlimDash Satellite (same access rules as the pages).
- View background image on types 1 and 2: a light version (one small image, filling the page, no repeat).
- Dashboard option `hide_tabs` to hide the tab bar (off by default).
- `thermostat` card like Home Assistant: dial with the set point and the current temperature (drag the
  handle to set the temperature), action, - / + buttons, colours of the mode (heat, cool, auto).
  A menu (three dots, top right) changes the mode: off, heat, cool, auto.
- `features` of the thermostat and tile cards: `climate-hvac-modes` (`style: icons` available) and
  `climate-fan-modes`; on the thermostat card they are shown as buttons at the bottom, like in Home Assistant.
- Thermostat card option `show_current_as_primary`: swaps the set point and the current temperature.
- History and statistics graphs show their scale (graduations, unit, times or dates), with a second scale on the
  right for a second unit; `min_y_axis` and `max_y_axis` are used.
- Curves are more detailed: one point every 5 minutes over 24 hours on recent devices (every 15 minutes on old
  ones), instead of the same number of points for any duration.
- Sensor card and tile trend graph like Home Assistant: one point per hour and a rounded line (`detail: 2` for
  more detail).
- Cover features of the tile card: `cover-position` (position slider), `cover-position-favorite` (favourite
  positions buttons), in the colour of the tile; the stop button is hidden when the cover cannot stop.

### Fixed
- Card set to full width (`grid_options: columns: full`) in a section spanning several columns: it takes the whole width of the section, not half of it (bubble-card on the Redmi A9 view).
- Small camera cards (e.g. four in a grid on an iPad in portrait): no black band under the image any more.
- Sections spanning several columns (`column_span`): the cards are placed like in Home Assistant, whose grid then has 12 columns per column spanned (two camera cards of 12 columns sit side by side in a section of two columns). Camera cards also follow `grid_options.columns`.
- Camera cards: `picture-entity` shows its own camera entity, like Home Assistant, instead of an old `camera_image` left in the card (several cards showed the same camera). `custom:webrtc-camera` and `custom:advanced-camera-card` use the same rule: the card's own entity first. `custom:webrtc-camera` also accepts `url: camera.xxx`.
- `custom:bubble-card`: same icon colours on types 1, 2 and 3. Temperatures are green and humidities blue; on type 1,
  the sub-buttons took the colour of the card.
- `custom:digital-clock` now follows `grid_options.rows` (exact height), so columns of a view end at the same height.
- Icon-only buttons (`custom:button-card`, `custom:mushroom-template-card` with an icon and a tap action but no text) are no longer dropped.
- Cover position slider inverted like the new Home Assistant one: the bar shows the closed part (empty when open).
- A horizontal stack inside a horizontal stack keeps its cards on one line, with equal widths.
- Light theme: pale favourite colours of a lamp have a thin outline, like in Home Assistant.
- Old browsers (Android 4.4 WebView, old WebKit): tab icons shown again; a horizontal stack inside another no longer overlaps or pushes cards off screen.
- Old browsers: stack in a stack fixed in the Samsung browser; tab and badge icons stay on the line of their text in Chromium 30.
- SlimDash Satellite app: the page fills the width at any zoom level.
- Lit tiles (bubble card, cover) use the theme card colour; button tiles in a row are centred vertically.
- Same margins and 8 px gaps between cards in the three device types, including the stack inside a stack.
- Old browsers: the cards of a stack inside a stack have the height of their row.
- History and statistics graphs: colour names set in the card (e.g. `purple`) are used.
- Badges: `tap_action` (e.g. toggle) now works, and `show_state` / `show_icon` are used.
- Light theme: the icon of a lamp lit in white no longer disappears (badges and tiles).
- Sensor card: the bottom of the curve is no longer cut.
- Graphs: curves of the same unit now share one scale.
- Graphs: curve colours like Home Assistant (accent colour of the theme for the sensor card and tiles, palette for
  history and statistics graphs) instead of a colour by type of measurement, so two temperatures no longer look the
  same. The colours set in the cards are kept; the statistics-graph-chart-card keeps its colours by type.
- Light theme: a curve colour that is too light (e.g. white), including the colour thresholds, is darkened so
  the graph stays visible.
- Type 0 (e-reader image): in the statistics graph cards, the values are aligned (humidity on the baseline of the
  temperature, pressure above it).
- A request to run an action without a valid action number (missing or negative) no longer runs the last action;
  it is rejected.
- Tile cards: `state_content` is handled, e.g. `last_changed` shows a relative time ("3 hours ago").
- Bubble card: the card `state_content` (e.g. last updated) is shown under the name.
- Temperatures of climate entities (tiles, thermostat) use the temperature unit of Home Assistant
  (Fahrenheit was shown as Celsius).
- A dashboard added in the options can be saved without touching "Tabs at the bottom".
- The climate action ("Heating", "Idle"...) and the fan modes use the language of Home Assistant.

### Changed
- SlimDash Satellite: the zoom now makes the cards smaller or bigger, cameras included, instead of stretching the columns. At 100 % two columns fill a 1024 px screen, at 50 % the page takes half of the width, at 200 % there is one column. (Test of a rule, it may change.)
- **Breaking change, cameras**: a camera is now only a Home Assistant camera entity (`camera.xxx`), shown as one image per second on all types. SlimDash no longer talks to Frigate: the `frigate_url` option is removed, and there are no faster images or live video any more. Streams (RTSP, WebRTC) and cameras that are not entities are not supported. See "Cameras" in the documentation.
- Options: an empty `views` means `0` (first view), an empty `device` means `auto`.

## 0.8.71

### Added
- Language: SlimDash now uses the language of Home Assistant (English by default) for number formats,
  month and day names, "3 minutes ago" texts and dates. Supported: en, fr, de, es, it, pt, nl, ru, pl, hu.
  Other languages fall back to English (state labels still come from Home Assistant).

### Fixed
- The add-on page now links to the GitHub repository.

### Changed
- All the documentation is now in English (README, DOCS, guides, development notes).
- The texts shown by the app (default view names, error messages, diagnostics page) and the log
  messages are in English.
- A single Kindle folder, `kindle-k4/` (guide, extension, Windows install script).

## 0.8.69
### Added
- Beta installation through a custom repository (My Home Assistant button and steps in the README).

## 0.8.65 - 0.8.68
### Added
- Illustrations in the README and in the Info tab.
### Fixed
- Markdown card with `text_only`: no border, background or shadow.

## 0.8.61 - 0.8.64
### Added
- View background image (type 3), with the Home Assistant settings; the image is shrunk to the screen.
- Phone notch / front camera: content kept out of the notch, background up to the screen edge.
### Changed
- No tab bar when a dashboard publishes a single view.

## 0.8.59 - 0.8.60
### Added
- Sections spanning several columns (`column_span`) use the whole available width.
- Full screen at the first touch on the page.

## 0.8.56 - 0.8.58
### Added
- Type 0: the view drawn as a greyscale PNG image (`/<dashboard>.png?view=N`) for e-readers, with an
  extension and a guide for the non-touch Kindle 4.

## 0.8.52 - 0.8.55
### Added
- `picture` card (file, uploaded image or image entity).
- Info / documentation sections: Why, Tip (debloat your device) and Warning (battery, network security).

## 0.8.42 - 0.8.51
### Added
- Cameras through Frigate (address taken from the Frigate integration), live video on type 3.
- `light` card (270 degree brightness dial) and its light theme rendering.
- Trying a type from the address: `?type=1`, `2` or `3`.
### Fixed
- Crashes of the Android 4.4 browser with camera images; lost taps on icons.

## 0.8.30 - 0.8.41
### Added
- Timestamp sensors like Home Assistant (uptime, "... ago").
- Theme effects (translucent background, blur, edge highlight) on modern browsers.
- Energy view: large statistics graph, curves with fill.
- Connection dot fixed at the top right.

## 0.8.17 - 0.8.29
### Added
- `energy-self-sufficiency-gauge` card, Home Assistant Material Design icons (7,447 icons).
- Theme per view, light and dark themes; light colours with a rainbow box and hue bar.
- View tabs like Home Assistant.
- Bubble card sub-buttons in the new format.

## 0.8.5 - 0.8.16
### Added
- Sizes, theme colours and state labels taken from Home Assistant; `color` option of tiles and buttons.
- Lights: real icon colour, favourite colours, brightness and temperature sliders.
- Columns of 500 px at most, two columns in landscape, like the Home Assistant sections views.
### Fixed
- Galaxy Tab 3 browser without `calc()`.
