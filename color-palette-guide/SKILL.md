---
name: color-palette-guide
description: Ranked colour-palette suggestions for figures and graphics, built on Crameri et al. 2020 (Nature Communications 11:5444) "The misuse of colour in science communication" colour map flowchart. Use RColorBrewer (plus scico) for R and pypalettes (plus cmcrameri) for Python. Load this skill whenever a new project is being set up and a colors.yaml (or colors.tsv / colors.json / R/colors.R) is being created or extended, and also whenever choosing colours for stat plots, heatmaps, UMAPs, volcano/PCA plots, line plots, schematics, flowcharts, line diagrams, slides, or any text-on-colour display, even if the user only says "pick colours", "palette", "colour scheme", "colourmap" or "what colours should I use".
---

# color-palette-guide

Choose colours by what the data *is*, not by what looks nice. The Crameri guide
reduces this to a few yes/no questions, and each answer maps to a palette class.
This skill turns those answers into ranked, concrete palette picks (RColorBrewer
for R, pypalettes for Python) and records them in the project's `colors.yaml`
so every later figure reuses them.

Source of the decision logic: Crameri, Shephard & Heron (2020), Nat. Commun.
11:5444, doi:10.1038/s41467-020-19160-7; flowchart CC BY-SA 4.0, s-Ink.org.
Cite it in the methods/README when a non-trivial palette choice matters.

## When this runs with colors.yaml

Per the user's global rules, `colors.yaml` maps every sample and group to a
fixed colour. Keep that: `samples:` and `groups:` stay exactly as the user's
global instructions describe (Okabe-Ito for <=8 categories). This skill adds the
parts colors.yaml usually lacks: colours for *continuous* data, missing values,
and non-data graphics. Never overwrite existing `samples`/`groups` entries, and
show the proposed file to the user before saving or committing it.

## Step 1 - Detect the language

- R project (`.R`, `.Rmd`, `renv.lock`, Seurat): use `RColorBrewer`. Read `references/r-brewer.md`.
- Python project (`.py`, `.ipynb`, `environment.yml`): use `pypalettes`. Read `references/python-pypalettes.md`.
- Both: write both `source` entries in the yaml.

Installed on this machine: `RColorBrewer`, `scico` (R 4.5.3); `pypalettes`,
`cmcrameri` (pyenv Python 3.11.9). Any other missing package is not installed
silently: say what you would install and why, and wait (global rule 3). In an
renv project use `renv::restore()` first, not `install.packages()`.

## Step 2 - Classify the data (the flowchart)

Ask in this order and stop at the first terminal answer:

1. **Ordered?** No -> **categorical**. Skip to Step 4.
2. **Central value that matters** (anomaly, log2FC around 0, z-score)?
   - All values diverge from / converge to it -> **diverging**
   - Centre exists but values do not diverge from it -> **multi-sequential** (two sequential maps joined; use a diverging map and say so)
   - No centre, data is periodic (angles, time of day, phase) -> **cyclic**
   - No centre, not periodic -> **sequential**
3. **Low-amplitude variation critical?** Yes -> **continuous** (smooth ramp); No -> **discrete** (few bins). Bins read as easier to look up; ramps preserve subtle gradients.
4. **Missing values (NaN/NA)?** Colour them something that is *not* the figure background and not on the ramp (mid-grey is the safe default).
5. **Colour combination:** light figure background -> dark colours for high values (and for the centre of a diverging map: light centre); dark background -> light colours for high values / dark centre.

Reasons behind the rules, so edge cases can be reasoned out: viewers read
lightness as magnitude, so lightness must change monotonically along a
sequential map (rainbow/jet/`Spectral` break this and invent false boundaries);
about 1 in 12 men are red-green colour-blind, so ordering must survive loss of
hue; and a colour equal to the background reads as "no data".

## Step 3 - Pick from the ranked list

Rank 1 is the default; use rank 2/3 only when rank 1 clashes with an already
used colour in the project or the user asks for alternatives. The concrete
ranked names live in the reference file for the language. Always say which
class you detected and why (one line), so the user can correct the
classification, since that is where mistakes actually happen.

Never use for ordered data: rainbow, `jet`, `hsv` (except as a true cyclic map), `scale_*_hue()` defaults, or `Spectral`/`RdYlGn` for anything the audience must read quantitatively. Viridis is fine for continuous variables (global rule) but not for categorical sample IDs.

## Step 4 - Non-data graphics (the same logic, applied by role)

Colour here carries *role*, not magnitude, so use a small fixed set and reuse it.
Record these under `roles:` in colors.yaml.

| Use | Guidance | Default (light bg) |
|---|---|---|
| **Stat plots / categorical** | Okabe-Ito <=8; extra categories from Brewer `Dark2`/`Set2`/`Paired` (R) or a pypalettes categorical palette (Py). Pair colour with shape/linetype when >4 groups. | colors.yaml `samples`/`groups` |
| **Line plots / line diagrams** | Lines are thin, so need high-contrast hues; max ~6-8 lines, add direct labels and vary linetype. Neutral reference/baseline lines in grey, the series of interest in the strongest colour. | line `#4D4D4D`, grid `#E5E5E5` |
| **Schematics** | One accent colour for the thing the figure is about; everything else grey or a tint of one hue. Fill = light tint, outline = dark shade of the same hue. | accent from group colour |
| **Flowcharts** | Colour by node *type* (start/process/decision/end), <=4-5 types; light fills with dark text; arrows neutral dark grey. Do not use red/green alone for yes/no: add labels. | fills from sequential tints of 1-2 hues |
| **Text on colour / slides** | Text needs contrast >= 4.5:1 against its fill (WCAG AA; 3:1 for >=18 pt). Dark text on light tints, white on dark shades. Use `scripts/check_palette.py --contrast FG BG` to verify. | text `#1A1A1A`, on-dark `#FFFFFF` |
| **Heatmaps / UMAP expression** | Sequential for expression, diverging (centred on 0) for scaled/log2FC, grey for NA. Pass the same group colours to annotation bars. | see ranked list |

Typography reminders from the user's global rules still apply (Arial, +2 pt floor).

## Step 5 - Write to colors.yaml

Add these top-level keys next to `samples:` and `groups:`. Existing loaders that
read only `samples`/`groups` keep working. Names must be valid names in the
chosen package (verify: R `RColorBrewer::brewer.pal.info`, Python
`scripts/check_palette.py NAME`).

```yaml
palette_guide:
  source: RColorBrewer          # or pypalettes
  reference: "Crameri et al. 2020, Nat. Commun. 11:5444"
  background: light             # light | dark; flips high-value direction
  na: "#B3B3B3"                 # missing values; never the background colour
  sequential: {name: Blues, rank_alternatives: [YlGnBu, Greens]}
  diverging:  {name: RdBu,  center: 0, rank_alternatives: [PuOr, BrBG]}
  cyclic:     {name: twilight}  # see reference file for the R fallback
  continuous_vs_discrete: continuous   # continuous if low-amplitude detail matters

roles:                          # schematics, flowcharts, line diagrams, text
  background: "#FFFFFF"
  text: "#1A1A1A"
  text_on_dark: "#FFFFFF"
  line: "#4D4D4D"
  gridline: "#E5E5E5"
  accent: "#D55E00"
  node_start: "#E6F0FA"
  node_process: "#F2F2F2"
  node_decision: "#FDF1DC"
  node_end: "#E8F4EA"
```

Fill `accent` and node colours from the project's own group colours or tints of
them (not arbitrary new hues) so schematics match the data figures. Then show
the file and ask which colours to swap; do not substitute a different palette
silently.

## Quick self-check before finishing

- Did I state the data class and the Crameri reason for it?
- Is every ordered-data map lightness-monotonic and colour-blind-safe?
- NA colour differs from background and from the ramp?
- Text contrast >= 4.5:1 for any text-on-fill role?
- Existing `samples`/`groups` untouched, file shown before saving?
