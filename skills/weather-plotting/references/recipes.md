# Weather Plotting Recipes

Each recipe is a complete script that passes `scripts/check_layout.py` at the
width it was written for. Replace the synthetic data with real fields and keep
the sizes, levels and labels.

## Two Global Maps With One Shared Colorbar

Full page width (7.2 in). One set of levels for both panels, the seam closed
with `add_cyclic_point`, and `transform=ccrs.PlateCarree()` because the data
are on a latitude–longitude grid.

```python
import numpy as np
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
from cartopy.util import add_cyclic_point
import cmocean  # noqa: F401  (registers the cmo.* colormaps)

lon = np.arange(0, 360, 1.5)
lat = np.arange(-90, 90.1, 1.5)
fields = {"Day 3": np.cos(np.deg2rad(lat))[:, None] * np.sin(np.deg2rad(2 * lon))[None, :],
          "Day 7": 2 * np.cos(np.deg2rad(lat))[:, None] * np.sin(np.deg2rad(2 * lon))[None, :]}

levels = np.linspace(-2, 2, 17)                      # one scale for every panel
fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.0), layout="constrained",
                        subplot_kw={"projection": ccrs.Robinson()})
for ax, (title, field) in zip(axs, fields.items()):
    data, clon = add_cyclic_point(field, coord=lon)  # closes the seam at 0°/360°
    m = ax.contourf(clon, lat, data, levels=levels, cmap="cmo.balance",
                    extend="both", transform=ccrs.PlateCarree())
    ax.coastlines(linewidth=0.4, color="0.2")
    ax.set_global()
    ax.set_title(title, fontsize=8)
cb = fig.colorbar(m, ax=axs, shrink=0.85, aspect=25, pad=0.01)
cb.set_label("Z500 error (dam)", fontsize=8)
cb.ax.tick_params(labelsize=7)
fig.savefig("map_pair.png", dpi=300, bbox_inches="tight", pad_inches=0.02)
```

## Skill Against Lead Time

One column (3.5 in). The model in color, the operational baseline dashed gray,
climatology dotted, and an uncertainty band from block resampling.

```python
import numpy as np
import matplotlib.pyplot as plt

lead = np.arange(1, 11)                              # days
rng = np.random.default_rng(0)
scores = {"Model": 40 * lead**0.9, "IFS HRES": 44 * lead**0.9}
styles = {"Model": dict(color="C0"), "IFS HRES": dict(color="0.4", linestyle="--")}

fig, ax = plt.subplots(figsize=(3.5, 2.4), layout="constrained")
for name, rmse in scores.items():
    band = 0.05 * rmse                               # e.g. from block bootstrap
    ax.plot(lead, rmse, label=name, linewidth=1.2, **styles[name])
    ax.fill_between(lead, rmse - band, rmse + band, alpha=0.2, linewidth=0,
                    color=styles[name]["color"])
ax.plot(lead, np.full(lead.shape, 400.0), color="0.6", linewidth=0.8, linestyle=":",
        label="Climatology")
ax.set_xlabel("Lead time (days)", fontsize=8)
ax.set_ylabel("Z500 RMSE (m² s⁻²)", fontsize=8)
ax.set_xlim(1, 10)
ax.set_ylim(0, None)
ax.tick_params(labelsize=7)
ax.legend(fontsize=7, frameon=False, loc="lower right")
fig.savefig("skill_lead.png", dpi=300, bbox_inches="tight", pad_inches=0.02)
```

## Power Spectrum By Lead Time

One column. Log–log against total wavenumber, with wavelength on a secondary
axis. Falling power at high wavenumber with lead time is smoothing, not skill.

```python
import numpy as np
import matplotlib.pyplot as plt

k = np.arange(1, 400)                                # total wavenumber
target = k ** -3.0
forecasts = {"Day 1": target * np.exp(-k / 300), "Day 5": target * np.exp(-k / 120),
             "Day 10": target * np.exp(-k / 60)}
earth_circumference_km = 40075.0

fig, ax = plt.subplots(figsize=(3.5, 2.6), layout="constrained")
ax.loglog(k, target, color="k", linewidth=1.2, label="ERA5")
for (name, power), shade in zip(forecasts.items(), ("C0", "C1", "C3")):
    ax.loglog(k, power, color=shade, linewidth=1.0, label=name)
ax.set_xlabel("Total wavenumber", fontsize=8)
ax.set_ylabel("Power (arbitrary units)", fontsize=8)
ax.tick_params(labelsize=7, which="both")
def to_km(w):                                        # wavenumber <-> wavelength
    return earth_circumference_km / np.maximum(w, 1e-6)
top = ax.secondary_xaxis("top", functions=(to_km, to_km))
top.set_xlabel("Wavelength (km)", fontsize=8)
top.tick_params(labelsize=7, which="both")
ax.legend(fontsize=7, frameon=False, loc="lower left")
fig.savefig("spectrum.png", dpi=300, bbox_inches="tight", pad_inches=0.02)
```

## Scorecard

One column. The relative RMSE change against a baseline on a diverging
colormap centered on zero, with significant cells marked.

```python
import numpy as np
import matplotlib.pyplot as plt
import cmocean  # noqa: F401

rows = ["Z500", "T850", "T2m", "U10", "MSLP", "Q700"]
leads = [1, 2, 3, 5, 7, 10]                          # days
rng = np.random.default_rng(1)
diff = rng.uniform(-15, 10, size=(len(rows), len(leads)))   # % RMSE change vs baseline
significant = rng.random(diff.shape) > 0.4

limit = np.abs(diff).max()
fig, ax = plt.subplots(figsize=(3.5, 2.4), layout="constrained")
m = ax.pcolormesh(diff, cmap="cmo.balance", vmin=-limit, vmax=limit,
                  edgecolors="white", linewidth=0.5)
for i, j in zip(*np.nonzero(significant)):
    ax.text(j + 0.5, i + 0.5, "•", ha="center", va="center", fontsize=7)
ax.set_xticks(np.arange(len(leads)) + 0.5, [str(d) for d in leads])
ax.set_yticks(np.arange(len(rows)) + 0.5, rows)
ax.invert_yaxis()
ax.set_xlabel("Lead time (days)", fontsize=8)
ax.set_ylabel("Variable", fontsize=8)
ax.tick_params(labelsize=7, length=0)
cb = fig.colorbar(m, ax=ax, aspect=20, pad=0.02)
cb.set_label("RMSE change vs. IFS (%)", fontsize=8)
cb.ax.tick_params(labelsize=7)
fig.savefig("scorecard.png", dpi=300, bbox_inches="tight", pad_inches=0.02)
```

## Quick Map With earthkit-plots

The `ekp.geo` shortcut adds the colorbar, units and title itself, so there is
no `.legend()` call. Check the installed version's documentation: the 1.0 API
differs from 0.x.

```python
import numpy as np, xarray as xr, earthkit.plots as ekp
lon = np.arange(0, 360, 2.5); lat = np.arange(90, -90.1, -2.5)
da = xr.DataArray(280 + 20*np.cos(np.deg2rad(lat))[:, None] * np.ones(lon.size)[None, :],
                  coords={"latitude": lat, "longitude": lon}, dims=("latitude", "longitude"),
                  name="t2m", attrs={"units": "K", "long_name": "2 metre temperature"})
ekp.geo.contourf(da, domain="Europe").coastlines().gridlines().title("T2m").save("ekp.png")
```
