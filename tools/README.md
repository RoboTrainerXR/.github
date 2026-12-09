Generators for the animated images in `profile/assets/`.

- `make_hero.py BANNER.png hero.svg`: banner with the 3000×900 key art, string pulses, wordmark sheen and tagline.
- `make_stats.py stats.svg`: odometer-style number cards.
- `make_flow.py flow.svg`: play → record → train strip.

`gameplay.webp` comes from the website's `assets/product/gameplay-loop.mp4` (420 px, 15 fps). `tasks.webp` is a 2×2 grid of four task clips from `assets/clips/` (12 fps). Both are encoded with Pillow.
