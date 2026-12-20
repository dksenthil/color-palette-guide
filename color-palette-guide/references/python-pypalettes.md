# Python: pypalettes ranked palettes

`pypalettes` (github.com/y-sunflower/pypalettes) ships 2500+ palettes plus the
matplotlib/seaborn maps. API (from the project docs):

```python
from pypalettes import load_palette, load_cmap
colors = load_palette("Fun")                      # list of hex strings
cmap   = load_cmap("Sunset2", cmap_type="continuous")   # or "discrete" (default)
# options: reverse=True, keep_first_n, keep_last_n, remove, repeat, shuffle
```

Installed (with `cmcrameri`) in the pyenv Python 3.11.9. Verified with the
checker: `viridis`, `cividis`, `magma`, `Blues`, `YlGnBu` sequential; `RdBu`,
`PuOr`, `BrBG`, `PRGn` diverging; `twilight`, `twilight_shifted` cyclic;
`Dark2` loads. Designer palettes: `Sunset`, `Arches2` pass as sequential;
`Acadia`, `Fun` are not lightness-ordered (categorical use only). pypalettes'
`RdBu` has slightly paler ends than matplotlib's.

## Important caveat: pypalettes names are mostly artistic

Most pypalettes palettes (e.g. `Sunset`, `Acadia`, `Arches2`, `Fun`) are
designer palettes with no guarantee of monotonic lightness or colour-blind
safety. Only trust a palette for *ordered* data after it passes the check:

```
python -I <skill-dir>/scripts/check_palette.py NAME [NAME ...]
```

It reports whether lightness (CIELAB L*) is monotonic (sequential), V-shaped
(diverging, light or dark centre) or cyclic (start ~ end), and so which
Crameri class the palette is fit for. Use the verdict, not the name, to decide.

Limit: the script judges lightness only. It cannot see hue problems, so
`jet`, `Spectral` and `RdYlGn` still come out as "diverging" even though they
are rainbow-like / red-green and stay on the avoid list. Check colour-blind
safety separately (known cb-safe: viridis, cividis, RdBu, PuOr, BrBG, Dark2,
Set2).

## Ranked candidates (verify with the script before writing to colors.yaml)

These are the matplotlib/seaborn maps that pypalettes is documented to include,
chosen because they are perceptually ordered. If `load_cmap` does not know a
name, fall back to `matplotlib.colormaps[name]`.

### Sequential
| Rank | Name | Why |
|---|---|---|
| 1 | `viridis` | Monotonic lightness, colour-blind safe, prints in greyscale |
| 2 | `cividis` | Best for colour-vision deficiency |
| 3 | `Blues`, `YlGnBu`, `magma` | Single/multi-hue alternatives |
Light bg: dark = high is guide-correct for `Blues`; `viridis`/`magma` run
dark -> light, so use `reverse=True` on a light background if high should be dark.

### Diverging
| Rank | Name | Why |
|---|---|---|
| 1 | `RdBu` | Light centre; default for log2FC / z |
| 2 | `PuOr` | Safe for red-green deficiency |
| 3 | `BrBG`, `PRGn` | Alternatives |
| avoid | `Spectral`, `RdYlGn`, `jet`, `rainbow`, `coolwarm` on white (dark-ish centre) | Not lightness-ordered / red-green |
Centre on zero: `matplotlib.colors.TwoSlopeNorm(vcenter=0)` or symmetric `vmin/vmax`.

### Cyclic
`twilight` (rank 1; matplotlib built-in, start = end), `twilight_shifted`
(rank 2), `hsv` only as a last resort (not perceptually uniform). Crameri's
`romaO`, `bamO`, `brocO`, `corkO`, `vikO` are installed via `cmcrameri`
(`from cmcrameri import cm; cm.romaO`); they are the true Crameri cyclic maps,
so prefer them over `twilight` when available.

### Categorical
Okabe-Ito first for <=8 (user's global default; define as a dict in
colors.yaml). Extras: use `load_palette(...)` with a palette that the script
labels categorical-safe, or matplotlib `tab10` / `Dark2` / `Set2` (cb for
Dark2/Set2). Pair with markers/linestyles beyond 4 groups.

## Using them

```python
import matplotlib as mpl, matplotlib.pyplot as plt
from pypalettes import load_cmap

mpl.rcParams["font.family"] = "Arial"          # user's global typography rule
cmap = load_cmap("viridis", cmap_type="continuous", reverse=True)
cmap.set_bad("#B3B3B3")                        # NaN colour; never the background
norm = mpl.colors.TwoSlopeNorm(vcenter=0)      # diverging only
```

seaborn: `sns.heatmap(df, cmap=cmap, center=0)`; categorical:
`palette=group_colors` (dict loaded from colors.yaml), not a pypalettes name.

Discrete vs continuous: low-amplitude variation critical -> `cmap_type="continuous"`;
otherwise `cmap_type="discrete"` with `keep_first_n`/`BoundaryNorm` bins.
