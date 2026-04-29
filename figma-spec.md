# Alert Reel Manufacturing — Figma Design Spec

> Reference document for rebuilding or maintaining this design in Figma.
> Companion to `design-tokens.json` (importable via Tokens Studio plugin).

## How to get the design into Figma

**Option A — html.to.design plugin** *(fastest, ~3 min)*
1. Open Figma → Plugins → search "html.to.design"
2. Run plugin → paste `http://localhost:8000` or upload zip of `Upbott/`
3. Layers, text, and styles are converted to native Figma nodes
4. Then run Tokens Studio → Load `design-tokens.json` to attach editable tokens

**Option B — Manual rebuild**
Use this spec as the source of truth. All measurements, colors, and typography below match `styles.css` exactly.

---

## Page architecture

```
┌─────────────────────────────────────┐  full-bleed
│ Util bar (frame-deep)               │  navy
├─────────────────────────────────────┤
│ Header (frame)                      │  navy — logo / search / actions
├─────────────────────────────────────┤
│ Primary nav (white)                 │  centered ul
├─────────────────────────────────────┤
│ Hero (full-bleed photo + overlay)   │  580px min-height
├─────────────────────────────────────┤
│ Stats row (3 equal cols)            │  white
├─────────────────────────────────────┤
│ Shop pair (2 equal cards)           │  white
├─────────────────────────────────────┤
│ Spotlight callout (panel-tint)      │  white tinted box
├─────────────────────────────────────┤
│ Quick-cat row (3 photos + descr.)   │  asymmetric 1:1:1:1.2
├─────────────────────────────────────┤
│ Section head — "New Arrivals"       │
│ Products (4-col grid)               │
├─────────────────────────────────────┤
│ Custom Manufacturing banner (amber) │
├─────────────────────────────────────┤
│ Brands block (frame)                │  navy — 4 white cards
│ CTA strip (frame)                   │  navy
│ Site footer (frame)                 │  navy — 3 cols
│ Footer base (frame-deep)            │  deeper navy — © + legal
└─────────────────────────────────────┘
```

**Layout grid**
- Max content width: `1400px`
- Section horizontal padding: `56px`
- Mobile (<768px): horizontal padding `20px`, all grids collapse to 1 column

---

## Color palette

### Brand
| Token | Hex | Usage |
|---|---|---|
| `frame` | `#1c3661` | Util bar, header, brands, CTA, footer bg |
| `frame-deep` | `#0f2347` | Footer base, util bar contrast |
| `frame-soft` | `#2a467a` | Frame interactive states |
| `accent` | `#f5b134` | CTAs, accent dot, hover borders |
| `accent-deep` | `#d99317` | Accent hover state |
| `accent-soft` | `#fdebcc` | Quick-cat description card bg |
| `cyan` | `#4ec3e8` | Brand secondary (sparingly) |

### Surface
| Token | Hex | Usage |
|---|---|---|
| `panel` | `#ffffff` | Page bg, cards |
| `panel-tint` | `#f5f7fb` | Spotlight callout |
| `soft` | `#eef2f6` | Product image bg |

### Ink
| Token | Hex | Usage |
|---|---|---|
| `ink` | `#0f1922` | Headlines, primary text |
| `ink-2` | `#2c3a44` | Body text |
| `ink-mute` | `#5f6b75` | Captions, labels |
| `ink-light` | `#8a96a3` | Placeholders |
| `rule` | `#dde4e9` | Borders |
| `rule-soft` | `#ecf0f2` | Inner dividers |

> **Rule**: never use `#000000`. Always `ink` or darker.

---

## Typography

**Display font**: `Outfit` (Google Fonts, weights 500/600/700/800)
**Body font**: `Manrope` (Google Fonts, weights 400/500/600/700)

| Style | Font | Size | Weight | Tracking | Line-height |
|---|---|---|---|---|---|
| Hero headline | Outfit | 60px (clamp 34→60) | 700 | -0.022em | 1.02 |
| Section title | Outfit | 28px (clamp 22→30) | 700 | -0.02em | 1.1 |
| Spotlight title | Outfit | 34px (clamp 24→34) | 700 | -0.022em | 1.1 |
| CTA strip title | Outfit | 32px (clamp 24→32) | 700 | -0.022em | 1.1 |
| Stat number | Outfit | 56px (clamp 40→56) | 800 | -0.03em | 1 |
| Product name | Outfit | 15px | 600 | -0.01em | 1.3 |
| Body | Manrope | 15px | 400 | 0 | 1.55 |
| Hero sub | Manrope | 16.5px | 400 | 0 | 1.6 |
| Spec value | Manrope | 14px | 500 | 0 | 1.5 |
| Eyebrow | Manrope | 11–12px | 600–700 | 0.14–0.22em | 1 |
| UI / nav | Manrope | 13–14px | 600 | 0.08em | 1 |

---

## Components

### Header (navy strip)
- Bg: `frame`
- Padding: `22px 56px`
- Grid: `auto 1fr auto` — logo / search / actions
- Logo height: `44px` (image)
- Search: `#fff` solid pill, `12px 20px` padding, max-width `520px`, focus = amber 3px ring

### Buttons
| Variant | Bg | Text | Padding | Radius |
|---|---|---|---|---|
| `cta-quote` | `accent` | `frame-deep` | `11px 20px` | `pill` |
| `btn--accent` | `accent` | `#fff` | `14px 22px` | `pill` |
| `btn--dark` | `frame` | `#fff` | `14px 22px` | `pill` |
| `btn--ghost` | rgba white | `#fff` | `14px 22px` | `pill` |

All buttons: `:active { transform: translateY(1px) }` for tactile feedback.

### Hero
- Min-height: `clamp(420px, 52vw, 580px)`
- Photo: `custom manufactured equipment.webp`, `object-fit: cover`, `object-position: 35% center`
- Overlay: 105° linear gradient `rgba(15,35,71,0.92)` → `rgba(15,35,71,0.15)`
- Content: max-width `620px`, padding `80px 56px 64px`, white text

### Stats row
- Grid: `1fr 1fr 1fr` (equal)
- Padding: `48px 56px`
- Each stat: `display: flex; align-items: center; gap: 20px`
- Border: 1px right border between, `min-height: 80px`
- Number: 56px Outfit weight 800
- "+" suffix in `accent` color

### Shop pair (2-card)
- Grid: `1fr 1fr` (equal)
- Gap: `24px`
- Card aspect: `16/10`
- Radius: `16px` (md)
- Hover: `translateY(-3px)` + image scale `1.04`
- Overlay: bottom gradient `rgba(6,20,28,0.7)` → transparent

### Spotlight callout
- Bg: `panel-tint`, border 1px `#e6ecf3`
- Grid: `0.95fr 1.05fr` (slight asymmetry)
- Min-height: `420px`, image stretches full height
- Padding: `40px`, gap: `36px`

### Quick-cats row
- Grid: `1fr 1fr 1fr 1.2fr`
- Gap: `20px`
- 3 image cards (5:4 aspect) + 1 description card with `accent-soft` bg

### Product card
- Bg: `#fff`, border 1px `rule`, radius `16px`
- Padding: `16px`, gap: `12px`
- Image area: 6:5 aspect, soft bg, contained image with 12px padding
- Wishlist: 32px circle, top-right
- Hover: lift 3px + scale image 1.04

### Custom Manufacturing banner
- Bg: amber gradient `#f5b134 → #e89e3c`
- Grid: `0.6fr 1fr` — image left, text right
- Min-height: `240px`
- Title color: `ink` (dark on amber for contrast)

### Brand card (in brands block)
- Bg: `#fff`, radius `16px`
- Min-height: `220px`, padding `36px 28px`
- Logo height: `140px` centered
- Shadow: `0 10px 30px -18px rgba(0,0,0,0.4)`
- Hover: lift 4px + deeper shadow

### Footer
- Bg: `frame` (top), `frame-deep` (base strip)
- 3-col grid: `0.9fr 1.4fr 1fr` — Quick Links / Newsletter / Visit
- Newsletter form: rounded pill with input + amber Subscribe button

---

## Imagery treatment

| Slot | File | Treatment |
|---|---|---|
| Hero | `custom manufactured equipment.webp` | `object-fit: cover`, position 35% center, navy gradient overlay |
| Shop pair 1 | `cord reels copy.webp` | full-bleed in 16:10, hover scale |
| Shop pair 2 | `cord reel power system copy.jpg` | full-bleed in 16:10, hover scale |
| Spotlight | `Winter power provided.jpg` | `object-fit: cover`, navy bg fallback |
| Quick-cat 1 | `Air hose reels copy 1.webp` | full-bleed |
| Quick-cat 2 | `SKU 5020 TFR.webp` | full-bleed |
| Quick-cat 3 | `SKU MCC2201.webp` | full-bleed |
| Products (4) | white-bg variants | contained with 12px padding, white card bg |
| CM banner | `custom manufactured equipment.webp` | cover, left half |
| Brand cards (4) | `1.png`–`4.png` | contained at 140px height, centered |

---

## Motion

- Default easing: `cubic-bezier(0.16, 1, 0.3, 1)`
- Durations: fast `180ms`, mid `280ms`, slow `600ms`
- Hero stagger-rise: 4 children at 50/150/250/350ms delays
- Card hover: lift `-3px` + image scale `1.04` (`600ms` ease)
- Reduced-motion: all transforms disabled

---

## Responsive breakpoints

| Width | Behavior |
|---|---|
| ≥1100px | Default desktop layout (specs above) |
| <1100px | Search hidden; shop pair → 1 col; quick-cats → 2 col; products → 2 col; brands → 2 col; spotlight stacks |
| <768px | All grids → 1 col; section padding `20px`; nav wraps |

---

## Files in this project

| File | Purpose |
|---|---|
| `index.html` | Markup |
| `styles.css` | All styles (~30KB) |
| `design-tokens.json` | Tokens Studio for Figma — colors, type, spacing |
| `figma-spec.md` | This document |
| `Logo.webp`, `1.png`–`4.png` | Brand assets |
| `*.webp`, `*.jpg` | Product photography |
