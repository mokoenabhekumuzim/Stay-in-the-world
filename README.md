# Stay in the Word — setup notes

## Folder structure
Put everything like this so the app can find the font and photos:

```
stay_in_the_word/
├── app.py
├── .streamlit/
│   └── config.toml
└── assets/
    ├── Moralana_DEMO.otf      <- already included
    └── backgrounds/           <- drop your own photos here
        ├── photo1.jpg
        ├── photo2.jpg
        └── ...
```

## Adding your calming background photos
Drop any `.jpg`, `.jpeg`, or `.png` files into `assets/backgrounds/`. The app reads
whatever is in that folder automatically and cross-fades between them in a slow,
continuous loop (about 8 seconds per photo) with a dark overlay on top so the
verse text stays easy to read. No code changes needed — just add or swap photos.
Good calming choices: soft skies, mountains, candlelight, open Bible pages, quiet
water.

## About the font (important)
Moralana is licensed under 1001Fonts' **Free For Personal Use** license:
- Free for personal, non-commercial use (which fits a personal devotional app).
- It may **not** be modified, and it may not be sold or offered as a separate download.
- If you ever plan to publish this app commercially or distribute it to generate
  income, you'd need to contact the font's author for a commercial license first.
- This is also the **DEMO** build of the font — it renders fine for headings, but
  double check the full character set if you use it for anything beyond the app title
  and verse references.

The font is embedded directly in the page's CSS (not offered as a separate
download to visitors), which keeps it within the personal-use/embedding terms.

## One fix from your original files
`config_toml.py` won't be picked up by Streamlit — the theme file needs to be
named exactly `config.toml` and live inside a `.streamlit/` folder next to
`app.py`. That's already set up correctly above.
