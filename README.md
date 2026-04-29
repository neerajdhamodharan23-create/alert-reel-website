# Alert Reel Manufacturing — Website

A static one-page website for Alert Reel Manufacturing, an industrial cord-reel and work-light manufacturer in Hamburg, NY. Built as a recreation of [alertreels.com](https://alertreels.com) using the AL MASAOOD TRADING aesthetic as a design reference, with rules from the [taste-skill](https://github.com/Leonxlnx/taste-skill) frontend design skill.

## Stack

- Plain HTML + CSS — no framework, no build step
- Two fonts (Google Fonts): **Outfit** (display) + **Manrope** (body)
- WebP / JPG / PNG assets, lazy-loaded below the fold
- Single-file portable variant (`design.html`) with all CSS and images base64-inlined

## Files

| File | Purpose |
|---|---|
| `index.html` | Multi-file source — markup |
| `styles.css` | All styles (~30KB) |
| `design.html` | Self-contained single file (~2.3MB, all images inlined) |
| `design-tokens.json` | Tokens Studio for Figma — colors, type, spacing |
| `figma-spec.md` | Design system reference document |
| `bundle.py` | Re-runs `python bundle.py` to regenerate `design.html` |
| `netlify.toml` | Netlify hosting config |

Plus images: `Logo.webp`, brand logos `1.png`–`4.png`, and product/marketing photography.

## Local development

```bash
python -m http.server 8000
# open http://localhost:8000
```

## Deployment

Deployed to Netlify. Any push to `main` triggers a redeploy if connected via the Netlify GitHub integration.

## Color palette

| Token | Hex | Use |
|---|---|---|
| `frame` | `#1c3661` | Navy header / footer / brands block |
| `frame-deep` | `#0f2347` | Util bar, footer base |
| `accent` | `#f5b134` | CTAs, focus rings |
| `cyan` | `#4ec3e8` | Brand secondary (sparingly) |
| `ink` | `#0f1922` | Off-black, primary text |
| `panel-tint` | `#f5f7fb` | Spotlight callout |

See `figma-spec.md` for full system.

## License

Design and copy are demonstration content. Brand names (Alert Reel, ProReel, ProLite, ShockStopper, WrapNCarry) belong to their respective owners.
