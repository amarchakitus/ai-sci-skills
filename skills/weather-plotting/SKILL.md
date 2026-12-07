---
name: weather-plotting
description: "Make maps and figures of weather and climate data that read correctly at their final size: matplotlib with cartopy or earthkit-plots, cmocean colormaps, fixed color scales, standard verification plots, little white space, readable text and no overlapping elements. Use when plotting gridded fields, forecast errors, skill scores, spectra or ensembles, building a QC gallery, or preparing any figure for a paper, talk or notebook."
---

# Weather Plotting

A figure is judged at the size a reader sees it, by someone who did not make
it. Most bad figures were fine in the notebook they were drawn in and then
shrunk into a journal column, where the labels became 4 pt and ran into each
other. Every rule here is applied at the final size, and every figure meant
for someone else is checked by rendering it.

## Choose The Tool

- **earthkit-plots** for maps straight from GRIB, netCDF, zarr or xarray,
  including HEALPix and reduced Gaussian grids, where its automatic titles,
  units and styles save work:
  `ekp.geo.contourf(da, domain="Europe").coastlines().gridlines().save("f.png")`.
  The `ekp.geo` shortcuts add their own colorbar, so do not call `.legend()`
  again; that draws a second one. `.save()` already crops tightly, and the
  matplotlib figure underneath is `.fig` for anything the shortcuts do not
  expose. The 1.0 API differs from the 0.x one: check the installed version's
  documentation before copying an older example.
- **matplotlib with cartopy** for publication figures that need full control:
  multi-panel layouts mixing maps and line plots, custom projections, shared
  colorbars, exact sizes.
- Keep one tool and one style across a paper's figures. A reader notices when
  fonts and colorbars change between Figure 2 and Figure 3.

`references/recipes.md` has tested code for the common figures below.

## Get The Map Right

- Do not assume array axis order or orientation. Check latitude order (north
  up), the longitude convention and seam (0–360 versus −180–180) and
  pressure-level order, and verify on a field with known structure, such as
  land–sea contrast in T2m, before trusting a gallery.
- Pass `transform=ccrs.PlateCarree()` for data on a latitude–longitude grid,
  whatever the map's projection. The data's coordinate system and the map's
  projection are different arguments, and omitting the first draws the field
  in the wrong place without an error.
- Close the seam of a global field with `cartopy.util.add_cyclic_point`
  before `contourf`, or a white line appears at the dateline or the prime
  meridian.
- Use `pcolormesh` for model output, which shows the grid as it is; use
  `contourf` with explicit levels when values are read off the map; never use
  `imshow` for latitude–longitude data.
- Choose a projection that shows the region the claim is about, including the
  poles when global: Robinson or Equal Earth for global means and errors, a
  polar stereographic projection for the Arctic or Antarctic, Lambert
  conformal for a mid-latitude region. State whether the field is on the
  model's native grid or regridded.
- Draw coastlines thin (0.3–0.5 pt) in dark gray, above the data. Label
  gridlines only on the left and bottom.

## Choose Colormaps By What The Field Is

- **Sequential** fields use cmocean: `cmo.thermal` for temperature,
  `cmo.rain` for precipitation, `cmo.speed` for wind speed, `cmo.dense` or
  `cmo.deep` for other magnitudes. `viridis` and `cividis` are the fallbacks.
- **Diverging** fields — errors, anomalies, differences, trends — use
  `cmo.balance` (or `cmo.curl`, `cmo.diff`; `RdBu_r` as fallback), centered on
  zero or the reference value with symmetric limits, `CenteredNorm` or
  `TwoSlopeNorm`.
- **Cyclic** fields — wind direction, phase, time of day — use `cmo.phase` or
  `twilight`.
- Never `jet`, `rainbow` or `hsv`. They invent boundaries that are not in the
  data and hide the ones that are.
- Use discrete levels (`contourf` levels or `BoundaryNorm`) for anything a
  reader will read values off. Precipitation gets roughly logarithmic levels
  (0.1, 0.5, 1, 2, 5, 10, 20, 50 mm) with dry areas left white.
- One color scale per variable across lead times, models and panels, so equal
  colors mean equal values. Panels that share a scale share one colorbar.
- Every colorbar names the variable and its units.

## Plot Verification The Standard Way

- **Skill against lead time:** lead time on a linear x axis in days, the score
  on y, baselines (climatology, persistence, IFS) in gray or dashed. Give each
  model the same color in every figure of the paper. Show uncertainty from
  block resampling as a band.
- **Scorecards:** the relative difference from a baseline, on a diverging
  colormap centered on zero, variables and levels as rows, lead times as
  columns, with significant cells marked.
- **Power spectra:** log–log, against wavenumber with wavelength in km on a
  secondary axis, forecast and target together at several lead times. This is
  the figure that tells skill from smoothing.
- **Ensembles:** spread–skill ratio against lead time with a reference line at
  1, rank histograms with the flat expected count marked, and postage-stamp
  grids of members on one shared scale.
- **Time series:** time on a linear x axis, with the climatological range as
  a band when it is the comparison.

## Make Text Readable At The Final Size

- Set `figsize` to the final printed or projected size before plotting, and
  set font sizes in points at that size. Never draw large and scale down.
- Take the width and minimum text size from the venue file in
  `paper-structure`. Without one, a journal column is about 3.5 in (89 mm) and
  a full page width about 7.2 in (183 mm), and a 16:9 slide is 13.33 in wide.
- Text is at least 7 pt in a paper, or the venue's minimum where it states a
  lower one, and at least 16 pt on a slide. Use at most three sizes in one
  figure: tick labels, axis labels, panel titles.
- Use a sans-serif font and write units in axis labels, as
  `Z500 RMSE (m² s⁻²)`.

## Minimize White Space

- Use `layout="constrained"` (earthkit-plots does by default) rather than
  `tight_layout` or hand-tuned `subplots_adjust`, and save with
  `bbox_inches="tight", pad_inches=0.02`.
- Share axes between panels and label only the outer ones. Put the variable
  or lead time in a row or column header instead of repeating it in every
  panel title.
- Give panels that share a scale one colorbar along the long side of the
  group, sized to it with `shrink` and `aspect`.
- Match the figure's aspect ratio to the maps' aspect ratio, so the layout
  does not pad map panels with empty bands. Reduce `w_pad`, `h_pad`, `wspace`
  and `hspace` through `fig.get_layout_engine().set(...)` when panels still
  float apart.
- Label panels (a), (b), (c) inside a corner of each panel rather than with a
  separate title line.

## Keep Elements From Overlapping

- Thin crowded tick labels with `MaxNLocator`, fixed gridline locations or a
  shorter format (`ConciseDateFormatter` for dates) before shrinking them.
  Rotate only when thinning would lose information.
- Put legends outside the data or in an area that verifiably has none; with
  many series, label lines directly at their ends or use one figure-level
  legend.
- Give annotations over a map a thin white outline (`path_effects`) rather than
  a box that hides the field.
- Check that colorbars, titles and the next panel's tick labels do not run
  into each other where panels meet.

## Check Every Figure By Rendering It

Run the layout checker on any figure meant for a paper, a talk or another
person, with the width it will be shown at:

```bash
python <skill-dir>/scripts/check_layout.py --final-width 3.5 -- make_figure.py [args]
```

Run it in the environment that makes the figure (`cvenv run --env NAME python ...`
on a cluster, as `python-env` describes). It runs the script, checks each
figure as it is saved — including earthkit-plots figures — and reports
overlapping, touching or cut-off text, a legend over data or text, text below
`--min-pt` (default 7) at the final width, overlapping panels, empty gaps and
margins, axes and colorbars without labels, duplicate colorbars, rainbow
colormaps, diverging colormaps not centered on zero, and panels sharing a
colormap with different limits. `--strict` exits 1 on any error. From Python,
`check_figure(fig, final_width_in=3.5)` returns the same list.

Then open the saved image and look at it at the final size. The checker cannot
see a legend over a filled map, contour labels that clutter, a projection that
cuts off the region of interest, or a color scale that saturates.

## Warn And Suggest When Making A Plot

After making a figure, report what the checker found and what you saw, in a
line or two, before calling it done. Fix layout problems you introduced
yourself. When the person asked for something a rule here argues against —
a rainbow colormap, different scales on panels they will compare, an
unannounced log axis, a dual y axis, a legend over the data — make what they
asked for, then say what you would change and why. Do not silently override an
explicit choice.

Suggest a better form when one exists: a scorecard instead of a table of
scores, small multiples instead of ten lines on one axis, a difference map
instead of two maps side by side, a power spectrum beside an RMSE gain that may
be smoothing. Say so when a figure was not made at its final size.
