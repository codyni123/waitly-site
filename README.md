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
- The layout is the family's (Red 10, Cardful, Liar's Dice, ipose); the colors are the app's (`DESIGN.md`).
  Green, orange and red are only ever a wait. Cyan is what you can tap.
- Copy: short, sentence case, lowercase "waitly", no em dashes. Say when waits are simulated, never make up
  waits, ratings or quotes for a real spot outside a labeled demo screen (Bloom Matcha and Cha Cha Boba are
  fictional), and keep "18 spots" true.
- Motion plays once and rests: the hero's wait goes 25, 12, 4 and an alert follows; each tile has one small
  scene; sections ease in. Nothing pulses or loops, and it's all off under Reduce Motion.
- `img/shots/` are the app's demo in the simulator, light and dark (`-appMode demo -openScreen …`).
- The support address is a link, never visible text, and comes from `SUPPORT_EMAIL` at build time.
- `img/appstore-badge.svg` is Apple's official badge artwork: don't restyle it.
