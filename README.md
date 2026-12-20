# color-palette-guide

A Claude Code skill that suggests ranked colour palettes using the Crameri et al. (2020) colour map flowchart
(*The misuse of colour in science communication*, Nat. Commun. 11:5444, doi:10.1038/s41467-020-19160-7).
R uses RColorBrewer (+ scico); Python uses pypalettes (+ cmcrameri). It loads when a project's `colors.yaml` is created
and covers stat plots, heatmaps, schematics, flowcharts, line diagrams and text-on-colour.

## Install

Option A, release file: download `color-palette-guide.skill` from the Releases page and install it in Claude
(or unzip it into `~/.claude/skills/`).

Option B, clone:

    git clone https://github.com/dksenthil/color-palette-guide.git
    cp -R color-palette-guide/color-palette-guide ~/.claude/skills/

Optional packages: RColorBrewer, scico (R); pypalettes, cmcrameri, numpy, matplotlib (Python).
The skill asks before installing anything.
