# R: RColorBrewer ranked palettes

All names below were checked against `RColorBrewer::brewer.pal.info` (R 4.5.3).
`cb` = flagged colour-blind-friendly by ColorBrewer. Max colours in brackets.

## Ranked by Crameri data class

### Sequential (ordered, no centre, light background: light = low, dark = high)
| Rank | Palette | Why |
|---|---|---|
| 1 | `Blues` (9, cb) | Single hue, cleanest lightness ramp; safe default |
| 2 | `YlGnBu` (9, cb) | Multi-hue, more distinguishable steps: use when low-amplitude variation matters |
| 3 | `Greens`, `Purples`, `Oranges` (9, cb) | Single-hue alternatives when blue is already taken |
| also | `YlOrRd`, `PuBuGn`, `OrRd`, `BuPu` (cb) | Multi-hue, good for heat/intensity |
| neutral | `Greys` | Backgrounds, de-emphasised layers |

### Diverging (central value, e.g. 0)
| Rank | Palette | Why |
|---|---|---|
| 1 | `RdBu` (11, cb) | Light centre, strong ends; default for log2FC / z-score |
| 2 | `PuOr` (11, cb) | Safest for red-green deficiency |
| 3 | `BrBG` (11, cb), `PRGn`, `PiYG` (cb) | Alternatives |
| avoid | `RdYlGn` (not cb), `Spectral` (not cb, rainbow-like), `RdGy` (not cb) | Break lightness ordering / red-green |

Centre the map on the true centre: `limits = c(-m, m)` with `m = max(abs(x))`,
or `scale_*_gradient2(midpoint = 0)`; otherwise the light centre misrepresents
zero.

### Categorical (unordered)
Okabe-Ito stays first for <=8 (user's global default). Brewer for extras:
| Rank | Palette | Notes |
|---|---|---|
| 1 | `Dark2` (8, cb) | Strong on white; good for lines and points |
| 2 | `Set2` (8, cb) | Softer; good for fills |
| 3 | `Paired` (12, cb) | Up to 12; pairs = related groups (e.g. treated/control per tissue) |
| avoid | `Set1`, `Set3`, `Accent`, `Pastel1/2` | Not cb / too saturated / too faint for lines and text |
Beyond 12 categories: `Polychrome::createPalette()` per global rules.

### Cyclic (angles, phase, clock time)
Brewer has **no** cyclic palette. Do not use a plain sequential ramp: its two
ends would differ. Options:
1. Stopgap with Brewer: mirror a palette so start = end,
   `p <- RColorBrewer::brewer.pal(9, "PuOr"); cyc <- c(p, rev(p)[-1])`
   (start = end, but lightness is not truly cyclic; label as approximate).
2. Proper Crameri cyclic maps (`romaO`, `bamO`, `brocO`, `corkO`, `vikO`) via
   `scico::scico(n, palette = "romaO")`. `scico` is installed (names verified
   with `scico_palette_names()`); prefer this over the mirrored stopgap. For
   ggplot use `scico::scale_fill_scico(palette = "romaO")`. Also available:
   `vik` (diverging), `batlow` (sequential).

## Using them

```r
library(RColorBrewer); library(ggplot2)

# discrete bins (low-amplitude detail NOT critical)
cols <- brewer.pal(7, "Blues")
scale_fill_brewer(palette = "Blues", direction = 1)        # categorical-style bins
scale_fill_fermenter(palette = "Blues", direction = 1)     # binned continuous

# continuous ramp (low-amplitude detail critical)
scale_fill_distiller(palette = "Blues", direction = 1, na.value = "grey70")
# NB: distiller's default direction = -1 puts DARK at LOW values;
# direction = 1 gives dark = high, which is what the guide asks for on a light bg.

# diverging, centred
scale_fill_distiller(palette = "RdBu", direction = -1, limits = c(-m, m))
# direction = -1 on RdBu gives red = high, blue = low; pick to match the field's convention.

# custom ramp for ComplexHeatmap / pheatmap
colorRampPalette(brewer.pal(9, "Blues"))(100)
```

ggpubr: pass a Brewer name directly, `palette = "Dark2"`, or a named colour
vector from colors.yaml. For heatmap annotation colours use the named
`sample_colors` / `group_colors` vectors, not Brewer.

Dark figure background: reverse direction (light = high) and swap the diverging
centre to dark.

## Missing values
`na.value = "grey70"` on white; `"grey40"` on dark backgrounds. Never white.
