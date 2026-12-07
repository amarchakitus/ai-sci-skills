# weather-plotting

Rules for maps and figures of weather and climate data: matplotlib with
cartopy or earthkit-plots, cmocean colormaps, one color scale per variable,
the standard verification plots, and layouts with little white space, readable
text and nothing overlapping. `SKILL.md` is what the agent reads;
[`references/recipes.md`](references/recipes.md) holds tested scripts for the
common figures.

Install it in Claude Code with
`/plugin install weather-plotting --marketplace amarchakitus/ai-sci-skills`, or
follow [`INSTALL.md`](../../INSTALL.md) for other agents.

## Layout checker

`scripts/check_layout.py` runs a plotting script and checks every figure it
saves, including figures saved by earthkit-plots:

```bash
python scripts/check_layout.py --final-width 3.5 -- make_figure.py [args]
```

It needs only matplotlib, so run it with the environment that makes the
figure. It reports, at the final width:

| Level | Finds |
| --- | --- |
| ERROR | overlapping or touching labels, text running into another panel, a legend over data or text, text cut off at the edge, text below `--min-pt` (default 7), overlapping panels |
| WARN | empty gaps between panels over `--max-gap` (0.25 in) and margins over `--max-margin` (0.1 in), axes or colorbars without labels, duplicate colorbars, rainbow colormaps, diverging colormaps not centered on zero, panels sharing a colormap with different limits |

`--strict` makes it exit 1 on any error. From Python,
`check_figure(fig, final_width_in=3.5)` returns the same findings and
`format_report(name, problems)` prints them.

It cannot judge what a person sees: a legend over a filled map, cluttered
contour labels, a saturated color scale. Look at the saved image as well.
