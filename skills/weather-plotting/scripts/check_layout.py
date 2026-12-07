#!/usr/bin/env python3
"""Check a matplotlib figure for layout and readability problems.

Two ways to use it:

    python check_layout.py [options] -- make_figure.py [script args]

runs the plotting script with the Agg backend and checks every figure just
before it is saved (including figures saved by earthkit-plots, which saves
through matplotlib), plus any figure still open at the end. Or, from Python:

    from check_layout import check_figure, format_report
    print(format_report("fig.png", check_figure(fig, final_width_in=3.5)))

Errors are problems a reader will see: overlapping text, text running into
another panel, a legend over another element, text cut off at the edge, text
smaller than the minimum at the final printed size, panels whose decorations
overlap. Warnings need a look: wide empty gaps or margins, an axis or colorbar
without a label, a rainbow colormap, a diverging colormap not centered on zero,
and panels that use one colormap with different limits.

Everything is measured at the figure's final size: pass `--final-width` with
the width the figure will be printed or projected at (a journal column, a
slide), and font sizes and distances are scaled to it. Without it, the saved
size is the final size.
"""
import argparse
import os
import runpy
import sys

if __name__ == "__main__":
    os.environ.setdefault("MPLBACKEND", "Agg")

import matplotlib  # noqa: E402
from matplotlib.colors import CenteredNorm, TwoSlopeNorm  # noqa: E402
from matplotlib.figure import Figure  # noqa: E402
from matplotlib.text import Text  # noqa: E402

RAINBOW = {"jet", "rainbow", "hsv", "gist_rainbow", "nipy_spectral", "gist_ncar",
           "gist_stern", "prism", "flag"}
DIVERGING = {"rdbu", "coolwarm", "bwr", "seismic", "puor", "brbg", "piyg", "prgn",
             "rdylbu", "rdylgn", "rdgy", "spectral", "cmo.balance", "cmo.curl",
             "cmo.delta", "cmo.diff", "cmo.tarn", "vik", "roma", "berlin", "managua",
             "vanimo"}


class Problem(object):
    def __init__(self, level, kind, message):
        self.level, self.kind, self.message = level, kind, message

    def __str__(self):
        return "{0:<5} {1}: {2}".format(self.level, self.kind, self.message)


def _renderer(fig):
    fig.canvas.draw()
    get = getattr(fig.canvas, "get_renderer", None)
    return get() if get else fig._get_renderer()


def _is_colorbar(ax):
    return getattr(ax, "_colorbar", None) is not None


def _is_geo(ax):
    return type(ax).__name__ == "GeoAxes" or hasattr(ax, "projection") and hasattr(ax, "coastlines")


def _names(fig):
    """A short readable name for every axes: panel N, its title, or the colorbar of panel N."""
    panels = [ax for ax in fig.axes if not _is_colorbar(ax)]
    names = {}
    for i, ax in enumerate(panels):
        title = ax.get_title() or ax.get_title(loc="left")
        names[ax] = "panel {0}{1}".format(i + 1, ' "{0}"'.format(title[:30]) if title else "")
    bars = {}
    for ax in fig.axes:
        if _is_colorbar(ax):
            owner = getattr(getattr(ax._colorbar, "mappable", None), "axes", None)
            bars.setdefault(owner, []).append(ax)
    for owner, axes in bars.items():
        for i, ax in enumerate(axes):
            number = " {0}".format(i + 1) if len(axes) > 1 else ""
            names[ax] = "colorbar{0} of {1}".format(number, names.get(owner, "a panel"))
    return names


def _duplicate_colorbars(fig, names):
    counts = {}
    for ax in fig.axes:
        if _is_colorbar(ax):
            mappable = getattr(ax._colorbar, "mappable", None)
            counts.setdefault(id(mappable), []).append(ax)
    out = []
    for axes in counts.values():
        if len(axes) > 1:
            owner = getattr(getattr(axes[0]._colorbar, "mappable", None), "axes", None)
            out.append(Problem("WARN", "colorbar", "{0} has {1} colorbars for the same data; remove the extra one".format(
                names.get(owner, "a panel"), len(axes))))
    return out


def _drawn_tick_labels(axis):
    try:
        ticks = axis._update_ticks()
    except Exception:
        ticks = axis.get_major_ticks() + axis.get_minor_ticks()
    labels = []
    for tick in ticks:
        for label in (tick.label1, tick.label2):
            if label.get_visible() and label.get_text().strip():
                labels.append(label)
    return labels


def _all_tick_labels(axis):
    out = set()
    for tick in list(axis.majorTicks) + list(axis.minorTicks):
        out.add(id(tick.label1))
        out.add(id(tick.label2))
    return out


def _gridliner_labels(ax):
    """Cartopy gridline labels, which are drawn by the Gridliner rather than the axes."""
    liners = list(getattr(ax, "_gridliners", []) or [])
    liners += [a for a in getattr(ax, "artists", []) if type(a).__name__ == "Gridliner" and a not in liners]
    labels = []
    for gl in liners:
        items = [getattr(item, "artist", item) for item in (getattr(gl, "_labels", None) or [])]
        if not items:
            items = list(getattr(gl, "label_artists", []) or [])
        for artist in items:
            if isinstance(artist, (tuple, list)):
                artist = next((a for a in artist if isinstance(a, Text)), None)
            if isinstance(artist, Text) and artist.get_visible() and artist.get_text().strip():
                labels.append(artist)
    return labels


def _texts(fig, names):
    """[(Text, description, owning axes or None, crowding group)] for every visible, non-empty text."""
    found, seen, tick_ids = [], set(), set()
    for ax in fig.axes:
        for which, axis in (("x", ax.xaxis), ("y", ax.yaxis)):
            tick_ids |= _all_tick_labels(axis)
            if not (ax.axison and axis.get_visible()):
                continue
            for label in _drawn_tick_labels(axis):
                found.append((label, '{0} tick label "{1}" of {2}'.format(
                    which, label.get_text(), names[ax]), ax, (which + " tick labels", ax)))
                seen.add(id(label))
        for label in _gridliner_labels(ax):
            if id(label) not in seen:
                found.append((label, 'gridline label "{0}" of {1}'.format(
                    label.get_text(), names[ax]), ax, ("gridline labels", ax)))
                seen.add(id(label))
    owners = {}
    for ax in fig.axes:
        for t in (ax.xaxis.label, ax.yaxis.label, ax.xaxis.get_offset_text(), ax.yaxis.get_offset_text(),
                  ax.title, getattr(ax, "_left_title", None), getattr(ax, "_right_title", None)):
            if t is not None:
                owners[id(t)] = ax
    for text in fig.findobj(Text):
        if id(text) in seen or id(text) in tick_ids:
            continue
        if not text.get_visible() or not text.get_text().strip() or text.get_alpha() == 0:
            continue
        if text.figure is None:
            continue
        owner = text.axes or owners.get(id(text))
        if owner is not None and not (owner.axison or text in (owner.title,)) and text in (owner.xaxis.label, owner.yaxis.label):
            continue
        where = names.get(owner, "the figure") if owner is not None else "the figure"
        found.append((text, '"{0}" in {1}'.format(text.get_text().strip()[:40], where), owner, None))
        seen.add(id(text))
    return found


def _legends(fig, names):
    out = []
    for ax in fig.axes:
        legend = ax.get_legend()
        if legend is not None and legend.get_visible():
            out.append((legend, "legend of " + names[ax], ax))
    for legend in getattr(fig, "legends", []):
        if legend.get_visible():
            out.append((legend, "figure legend", None))
    return out


def _intersects(a, b, tol):
    return (min(a.x1, b.x1) - max(a.x0, b.x0) > tol) and (min(a.y1, b.y1) - max(a.y0, b.y0) > tol)


def _inside(outer, inner, tol):
    return (inner.x0 >= outer.x0 - tol and inner.x1 <= outer.x1 + tol and
            inner.y0 >= outer.y0 - tol and inner.y1 <= outer.y1 + tol)


def _legend_texts(legend):
    items = list(legend.get_texts())
    title = legend.get_title()
    if title is not None:
        items.append(title)
    return {id(t) for t in items}


def check_figure(fig, final_width_in=None, min_pt=7.0, max_gap_in=0.25, max_margin_in=0.1,
                 tight=None, pad_inches=None):
    """Return a list of Problems for fig, measured at its final size."""
    if tight is None:
        tight = matplotlib.rcParams["savefig.bbox"] == "tight"
    if pad_inches is None:
        pad_inches = matplotlib.rcParams["savefig.pad_inches"]
    renderer = _renderer(fig)
    dpi = fig.dpi
    figbox = fig.bbox
    saved_width = fig.get_figwidth()
    if tight:
        saved_width = fig.get_tightbbox(renderer).width + 2 * float(pad_inches)
    scale = (final_width_in / saved_width) if final_width_in else 1.0
    tol = 0.5 * dpi / 72.0

    def inches(px):
        return px / dpi * scale

    problems = []
    names = _names(fig)
    texts = _texts(fig, names)
    legends = _legends(fig, names)
    boxes = []
    groups = {}
    for text, desc, owner, group in texts:
        try:
            box = text.get_window_extent(renderer)
        except Exception:
            continue
        if box.width > 0 and box.height > 0:
            boxes.append((text, desc, owner, box))
            groups[id(text)] = group

    # Text too small at the final size.
    small = {}
    for text, desc, owner, box in boxes:
        size = text.get_fontsize() * scale
        if size < min_pt - 0.05:
            small.setdefault(round(size, 1), []).append(desc)
    for size in sorted(small):
        examples = small[size]
        problems.append(Problem("ERROR", "small text", "{0} pt at final size (minimum {1} pt): {2}{3}".format(
            size, min_pt, "; ".join(examples[:3]), " and {0} more".format(len(examples) - 3) if len(examples) > 3 else "")))

    # Text overlapping text. Labels of one axis crowding each other are one problem.
    crowded = {}
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            ga, gb = groups.get(id(a[0])), groups.get(id(b[0]))
            if ga is not None and ga == gb:
                # Labels of one axis need a visible space between them, not just no overlap.
                if _intersects(a[3], b[3], -dpi / 72.0):
                    crowded.setdefault(ga, set()).update((id(a[0]), id(b[0])))
                continue
            if not _intersects(a[3], b[3], tol):
                continue
            problems.append(Problem("ERROR", "overlap", "{0} and {1}".format(a[1], b[1])))
    for (label, ax), members in crowded.items():
        problems.append(Problem("ERROR", "overlap", "{0} {1} of {2} overlap or touch; use fewer ticks, a shorter format or rotation".format(
            len(members), label, names.get(ax, "a panel"))))

    # Text running into a panel it does not belong to.
    panel_boxes = [(ax, ax.get_window_extent(renderer)) for ax in fig.axes if ax.get_visible()]
    figure_titles = {id(t) for t in (getattr(fig, "_suptitle", None), getattr(fig, "_supxlabel", None),
                                     getattr(fig, "_supylabel", None)) if t is not None}
    for text, desc, owner, box in boxes:
        if owner is None and id(text) not in figure_titles:
            continue
        for ax, axbox in panel_boxes:
            if ax is owner:
                continue
            if owner is not None and (ax in getattr(owner, "child_axes", []) or owner in getattr(ax, "child_axes", [])):
                continue
            if _intersects(box, axbox, tol):
                problems.append(Problem("ERROR", "overlap", "{0} runs into {1}".format(desc, names.get(ax, "a panel"))))

    # Legends over text, other panels or their own data.
    for legend, desc, owner in legends:
        lbox = legend.get_window_extent(renderer)
        own = _legend_texts(legend)
        for text, tdesc, towner, box in boxes:
            if id(text) in own:
                continue
            if towner is owner and owner is not None and _inside(owner.get_window_extent(renderer), box, tol) \
                    and not _intersects(lbox, box, tol):
                continue
            if _intersects(lbox, box, tol):
                problems.append(Problem("ERROR", "overlap", "{0} covers {1}".format(desc, tdesc)))
        for ax, axbox in panel_boxes:
            if ax is not owner and owner is not None and _intersects(lbox, axbox, tol):
                problems.append(Problem("ERROR", "overlap", "{0} runs into {1}".format(desc, names.get(ax, "a panel"))))
        if owner is not None:
            covered = 0
            for line in owner.get_lines():
                if not line.get_visible():
                    continue
                pts = line.get_transform().transform(line.get_xydata())
                covered += sum(1 for x, y in pts if lbox.x0 < x < lbox.x1 and lbox.y0 < y < lbox.y1)
            for coll in owner.collections:
                offsets = getattr(coll, "get_offsets", lambda: [])()
                if len(offsets) and coll.get_visible():
                    pts = coll.get_offset_transform().transform(offsets)
                    covered += sum(1 for x, y in pts if lbox.x0 < x < lbox.x1 and lbox.y0 < y < lbox.y1)
            if covered:
                problems.append(Problem("ERROR", "overlap", "{0} covers {1} data point(s); move it outside the data".format(desc, covered)))

    # Cut off at the figure edge (a tight save expands to fit, so only without one).
    if not tight:
        for text, desc, owner, box in boxes:
            if box.x0 < figbox.x0 - tol or box.y0 < figbox.y0 - tol or box.x1 > figbox.x1 + tol or box.y1 > figbox.y1 + tol:
                problems.append(Problem("ERROR", "cut off", "{0} extends past the figure edge".format(desc)))
        tb = fig.get_tightbbox(renderer)
        margins = {"left": tb.x0, "bottom": tb.y0, "right": fig.get_figwidth() - tb.x1,
                   "top": fig.get_figheight() - tb.y1}
        for side, value in margins.items():
            if value * scale > max_margin_in:
                problems.append(Problem("WARN", "margin", "{0:.2f} in of empty {1} margin; save with bbox_inches=\"tight\" or shrink the figure".format(value * scale, side)))

    # Gaps and overlaps between neighboring panels.
    panels = [(ax, ax.get_tightbbox(renderer)) for ax in fig.axes if ax.get_visible()]
    panels = [(ax, b) for ax, b in panels if b is not None]
    reported = set()
    for ax, a in panels:
        right = [(ax2, b) for ax2, b in panels if ax2 is not ax and b.x0 >= a.x0 + tol and
                 min(a.y1, b.y1) - max(a.y0, b.y0) > 0.5 * min(a.height, b.height)]
        above = [(ax2, b) for ax2, b in panels if ax2 is not ax and b.y0 >= a.y0 + tol and
                 min(a.x1, b.x1) - max(a.x0, b.x0) > 0.5 * min(a.width, b.width)]
        for group, axis in ((right, "x"), (above, "y")):
            if not group:
                continue
            if axis == "x":
                ax2, b = min(group, key=lambda p: p[1].x0)
                gap = b.x0 - a.x1
            else:
                ax2, b = min(group, key=lambda p: p[1].y0)
                gap = b.y0 - a.y1
            key = frozenset((id(ax), id(ax2)))
            if key in reported:
                continue
            reported.add(key)
            if gap < -tol:
                problems.append(Problem("ERROR", "overlap", "{0} and {1} overlap by {2:.2f} in".format(
                    names.get(ax, "a panel"), names.get(ax2, "a panel"), inches(-gap))))
            elif inches(gap) > max_gap_in:
                problems.append(Problem("WARN", "gap", "{0:.2f} in of empty space between {1} and {2}".format(
                    inches(gap), names.get(ax, "a panel"), names.get(ax2, "a panel"))))

    # Labels: an axis or colorbar without one.
    for ax in fig.axes:
        if _is_colorbar(ax):
            if not (ax.get_xlabel().strip() or ax.get_ylabel().strip()):
                problems.append(Problem("WARN", "no label", "{0} has no label; name the variable and units".format(names[ax])))
            continue
        if _is_geo(ax):
            continue
        for which, axis, getter, shared in (("x", ax.xaxis, "get_xlabel", ax.get_shared_x_axes()),
                                             ("y", ax.yaxis, "get_ylabel", ax.get_shared_y_axes())):
            if not _drawn_tick_labels(axis) or getattr(ax, getter)().strip():
                continue
            siblings = shared.get_siblings(ax)
            if any(getattr(s, getter)().strip() for s in siblings if s is not ax):
                continue
            if getattr(fig, "_supxlabel" if which == "x" else "_supylabel", None) is not None:
                continue
            problems.append(Problem("WARN", "no label", "{0} axis of {1} has tick labels but no axis label".format(which, names[ax])))

    # Colormaps.
    limits = {}
    for ax in fig.axes:
        if _is_colorbar(ax):
            continue
        for m in list(ax.images) + list(ax.collections):
            if not hasattr(m, "get_cmap") or getattr(m, "get_array", lambda: None)() is None:
                continue
            cmap = m.get_cmap().name
            base = cmap.lower()[:-2] if cmap.lower().endswith("_r") else cmap.lower()
            if base in RAINBOW:
                problems.append(Problem("WARN", "colormap", "{0} uses {1}, which is not perceptually uniform and misleads; use a cmocean or viridis map".format(names[ax], cmap)))
            norm = m.norm
            vmin, vmax = getattr(norm, "vmin", None), getattr(norm, "vmax", None)
            if base in DIVERGING and not isinstance(norm, (TwoSlopeNorm, CenteredNorm)) and \
                    vmin is not None and vmax is not None and abs(vmin + vmax) > 1e-6 * max(abs(vmin), abs(vmax), 1e-12):
                problems.append(Problem("WARN", "colormap", "{0} uses diverging {1} with limits {2:g} to {3:g}, not centered on zero; use symmetric limits or TwoSlopeNorm".format(names[ax], cmap, vmin, vmax)))
            if vmin is not None and vmax is not None:
                limits.setdefault(cmap, {}).setdefault((round(vmin, 6), round(vmax, 6)), []).append(names[ax])
    for cmap, by_limits in limits.items():
        if len(by_limits) > 1:
            parts = ["{0} ({1:g} to {2:g})".format(", ".join(sorted(set(v))), k[0], k[1]) for k, v in sorted(by_limits.items())]
            problems.append(Problem("WARN", "color scale", "panels share colormap {0} but not its limits: {1}; if they show the same variable, use one scale".format(cmap, "; ".join(parts))))

    problems += _duplicate_colorbars(fig, names)

    seen, unique = set(), []
    for p in problems:
        if str(p) not in seen:
            seen.add(str(p))
            unique.append(p)
    return sorted(unique, key=lambda p: (p.level != "ERROR", p.kind))


def format_report(name, problems, width_in=None):
    head = "check_layout: {0}{1}".format(name, " ({0:.2f} in wide at final size)".format(width_in) if width_in else "")
    if not problems:
        return head + ": no problems found"
    return "\n".join([head] + ["  " + str(p) for p in problems])


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Run a plotting script and check every figure it saves.",
        usage="%(prog)s [options] -- script.py [script args]")
    parser.add_argument("--final-width", type=float, help="width in inches the figure is printed or shown at")
    parser.add_argument("--min-pt", type=float, default=7.0, help="smallest allowed text size at final size (default 7)")
    parser.add_argument("--max-gap", type=float, default=0.25, help="largest allowed empty gap between panels, inches (default 0.25)")
    parser.add_argument("--max-margin", type=float, default=0.1, help="largest allowed outer margin, inches (default 0.1)")
    parser.add_argument("--strict", action="store_true", help="exit 1 when any ERROR is found")
    parser.add_argument("script", nargs=argparse.REMAINDER)
    args = parser.parse_args(argv)
    script = [a for a in args.script if a != "--"] if args.script[:1] == ["--"] else args.script
    if not script:
        parser.error("name the plotting script to run")

    checked, errors = set(), [0]
    original = Figure.savefig

    def run_check(fig, name, kwargs):
        bbox = kwargs.get("bbox_inches", matplotlib.rcParams["savefig.bbox"])
        tight = bbox == "tight"
        pad = kwargs.get("pad_inches", matplotlib.rcParams["savefig.pad_inches"])
        problems = check_figure(fig, args.final_width, args.min_pt, args.max_gap, args.max_margin, tight, pad)
        width = args.final_width or (fig.get_tightbbox(fig.canvas.get_renderer()).width + 2 * float(pad) if tight else fig.get_figwidth())
        sys.stderr.write(format_report(name, problems, width) + "\n")
        errors[0] += sum(1 for p in problems if p.level == "ERROR")
        checked.add(id(fig))

    def savefig(self, fname, *a, **kw):
        try:
            run_check(self, str(fname), kw)
        except Exception as exc:  # a checker bug must not cost the user their figure
            sys.stderr.write("check_layout: could not check {0}: {1}\n".format(fname, exc))
        return original(self, fname, *a, **kw)

    Figure.savefig = savefig
    import matplotlib.pyplot as plt
    plt.show = lambda *a, **k: None
    sys.argv = script
    status = 0
    try:
        runpy.run_path(script[0], run_name="__main__")
    except SystemExit as exc:
        status = exc.code if isinstance(exc.code, int) else (0 if exc.code is None else 1)
    for num in plt.get_fignums():
        fig = plt.figure(num)
        if id(fig) not in checked:
            run_check(fig, "unsaved figure {0}".format(num), {})
    if status:
        return status
    return 1 if args.strict and errors[0] else 0


if __name__ == "__main__":
    sys.exit(main())
