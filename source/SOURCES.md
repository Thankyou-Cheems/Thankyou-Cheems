# Profile artwork and content

The card layout, typography treatment and contribution-chart geometry are original work for this profile. No code or artwork was copied from PekingSpades/PekingSpades; its README provided a reference for a compact portfolio and theme-aware cards.

## Bomana launcher screenshot
- Public project: https://bomana.ruikang.wang/launcher/ and https://github.com/Thankyou-Cheems/Bomana
- Source: owner-selected December 21, 2026 public-facing launcher capture (J-35 illustration; Web 1.34.1 / Bridge 1.9.3 shown). Source SHA-256: 1b6cfcfe39d161e04e6a4bf501b199b14755d4f9bfb0df1b2e00724d94853329.
- Resolution: 1280 × 720. Resize to 960 × 540 and convert to JPEG (sharp / mozjpeg, quality 84); no interface data added or modified. The image shows the public launcher, not implementation details or an in-match UI.
- The owner approved the J-35 artwork for this profile. Lite and Standard source is public; Enhanced implementation and data remain private.
- \`bomana-preview.jpg.b64\` contains the self-contained preview input.

## Experience
- The owner approved a concise public description of their Tencent IEG technical game design internship. No internal project assets, issue identifiers, code, logs, metrics, or unpublished feature descriptions are included.

## SiguaD / 丝瓜地

- Public portal: https://siguad.icu/
- China-edition catalog: https://armor.siguad.icu/sigua/
- International catalog: https://armor.siguad.icu/squad/
- Shared wiki: https://wiki.siguad.icu/
- Original brand SVG: https://wiki.siguad.icu/assets/brand/siguad-wiki-logo.svg
- Public ZTD05 vehicle render: https://wiki.siguad.icu/assets/vehicles/cards/china/6c41cd8897bf8a5ad4f915b9a9fde17c534a97292e9e268cb4a0ace8b3d37fec.webp
- The card is a custom product overview using actual public brand/model artwork, not a screenshot. ZTD05 was converted from transparent WebP to palette PNG; brand SVG was rasterized and resized. Both are embedded as data images, with no external request at render time.
- Product features were checked against served frontend assets, public release notes (https://armor.siguad.icu/updates.json), and live public route responses on October 7, 2026. Browser interaction was not tested.
- The source site attributes game assets to Offworld Industries and corresponding rights holders, with China-edition materials attributed to Tencent and corresponding rights holders. Public availability is not a transfer of copyright or blanket relicensing.
- No private Sigua repository was read for this profile.

## AzothDesk
- Public repository: https://github.com/Thankyou-Cheems/AzothDesk
- Source: public \`oled.png\` (blob 7aa83b97414553d1955c75eae17a244d07e181ef); exact local copy verified against GitHub on December 22, 2026.
- The original sample OLED frame contains CPU/GPU/disk example readings; not a live screenshot or benchmark.
- \`azoth-oled.png.b64\` is the original public PNG encoded as base64. The new card embeds it in each of four theme/viewport SVGs.

## Contributions

PR authors and states checked December 22, 2026 through GitHub:

- https://github.com/gastownhall/beads/pull/2146 — Thankyou-Cheems, merged
- https://github.com/gastownhall/beads/pull/1782 — Thankyou-Cheems, merged
- https://github.com/gastownhall/beads/pull/1695 — Thankyou-Cheems, merged
- https://github.com/yuaotian/antigravity-proxy/pull/39 — Thankyou-Cheems, merged
- https://github.com/EasyTier/EasyTier/pull/1927 — Thankyou-Cheems, open

## Maintenance

Edit `source/profile.json`, then run `python3 scripts/generate_profile.py` from any working directory. The generator uses only the Python standard library and creates `README.md` plus twenty SVGs. There is no scheduled job or new CI workflow. PR statuses are a dated snapshot and should be rechecked when edited.

## Daily contribution calendar

The isometric green calendar is generated from GitHub's public contribution calendar: https://github.com/users/Thankyou-Cheems/contributions . It records the original daily counts and GitHub color levels, with no extra private-commit counts added. Dates are GitHub's week-aligned calendar window. Counts include qualifying contribution events, not only commits. See https://docs.github.com/en/account-and-profile/reference/profile-contributions-reference .

Private activity is reflected when the user's existing GitHub contribution visibility setting includes it. No repository identities, titles, commit messages, file contents, or private/public breakdown are included in the input or output. The recorded coverage is unknown because this generator does not inspect or change account settings.

`source/contributions.json` contains the aggregate daily data. `scripts/refresh_contributions.py` manually refreshes it from the public page and generates the four calendar SVGs, without credentials, private repository access, commits or pushes. Then run `python3 scripts/generate_profile.py` to refresh the README's date/count alt text. No scheduled workflow is installed.
