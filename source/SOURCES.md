# Profile artwork and content

The card layout, typography treatment and Sigua map illustration are original work for this profile. No code or artwork was copied from PekingSpades/PekingSpades; its README provided a reference for a compact portfolio and theme-aware cards.

## Bomana screenshot

- Public repository: https://github.com/Thankyou-Cheems/Bomana
- Source image: https://github.com/Thankyou-Cheems/Bomana/blob/dcf90c8929d84cbf370a99ff6d8b57631649102c/docs/assets/shots/web-app-current.webp
- Source image resolution: 1280 × 2089.
- Preview transformation: crop top 1280 × 950, resize within 880 × 654, encode JPEG quality 83 (Pillow, optimized), then base64. No interface elements or data were invented or replaced.
- The screenshot is public marketing material. It does not imply that all pictured functionality is included in the public source. Lite / Standard source is public; Enhanced implementation and data remain private.
- `bomana-preview.jpg.b64` is the self-contained preview input. SVG output embeds it; no external image fetch is required.

## Sigua

- Public product site: https://sigua.ruikang.wang/
- Product scope: Squad maps, line-of-sight and ballistics analysis.
- The image is an original map illustration, explicitly labeled as such, not a screenshot. No private repository content was accessed for this profile.

## Contributions

PR authors and states checked October 7, 2026 through GitHub:

- https://github.com/gastownhall/beads/pull/2146 — Thankyou-Cheems, merged
- https://github.com/gastownhall/beads/pull/1782 — Thankyou-Cheems, merged
- https://github.com/gastownhall/beads/pull/1695 — Thankyou-Cheems, merged
- https://github.com/EasyTier/EasyTier/pull/1927 — Thankyou-Cheems, open

## Maintenance

Edit `source/profile.json`, then run `python3 scripts/generate_profile.py` from any working directory. The generator uses only the Python standard library and creates `README.md` plus twelve SVGs. There is no scheduled job or new CI workflow. PR statuses are a dated snapshot and should be rechecked when edited.
