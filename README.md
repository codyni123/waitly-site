# waitly-site

Marketing, support and privacy site for the waitly iOS app (App Store Connect app 6796882485, source in
the private `codyni123/waitly` repo). Plain HTML and CSS, hosted on GitHub Pages from `main`.
Every page carries the Google Analytics tag for the "Waitly site" property (`G-53017XLJZ5`), from `head()` in `build.py`.

- Home: https://codyni123.github.io/waitly-site/ (App Store "Marketing URL")
- Support: https://codyni123.github.io/waitly-site/support/ ("Support URL", and Settings → Help and contact)
- Privacy: https://codyni123.github.io/waitly-site/privacy/ ("Privacy Policy URL")

## Editing

The HTML is generated: edit `build.py` (questions, support answers, nav) and `parts/` (home page, motion,
policy), then `SUPPORT_EMAIL=... ./publish.sh`. Preview: build, then serve the parent folder with
`python3 -m http.server` and open `/waitly-site/`.

- **Release day:** set `APP_STORE` in `build.py` to the App Store link and publish. "Coming soon" becomes
  Apple's badge everywhere.
- The privacy page's "This website" section (Google Analytics, GitHub Pages) is `WEBSITE` in `build.py`. Keep it true if
  a tracker is added, removed or moved.
- `parts/privacy.md` is a copy of the app's policy. Change the app's first; the two must match, and both must
  match the App Privacy answers and `PrivacyInfo.xcprivacy`.
- The look is waitly's own (December 2026): a drawn LA street (`parts/street.py`) whose line grows and shrinks
  through the day, San Francisco, the app's own font (the system stack, nothing loaded; all six sites share it), light only.
  Green, orange and red are only ever a wait. Teal is what you can tap.
- Copy: short, sentence case, lowercase "waitly", no em dashes. Say when waits are simulated, never make up
  waits, ratings or quotes for a real spot outside a labeled demo screen (Bloom Matcha and Cha Cha Boba are
  fictional), and keep "18 spots" true.
- The street is the only illustrated, colorful part. Everything below it uses the app's palette
  (`Waitly/DesignSystem/Theme.swift`): white, cool gray `#f1f2f4`, ink `#0b0c0e`, teal, and the wait colors.
- Teal `#0a7c8c` (the dark end of the app's accent gradient) is for buttons, the slider and the Regular plan.
  The alerts band is the light end, `#14c5db`, and takes dark text, never white.
- Big wait numbers use the app's exact green `#1f9e48`, orange `#d9700b` and red `#d32f27`. Small green and
  orange text uses darker shades (`--short`, `--medium`) so it stays readable.
- Motion answers the visitor: the hero's slider moves the hour, the sky, the line and the wait together;
  sections ease in once. Nothing pulses or loops, and it's all off under Reduce Motion.
- `img/shots/` are the app's demo in the simulator, light and dark (`-appMode demo -openScreen …`).
- The support address is a link, never visible text, and comes from `SUPPORT_EMAIL` at build time.
- `img/appstore-badge.svg` is Apple's official badge artwork: don't restyle it.
