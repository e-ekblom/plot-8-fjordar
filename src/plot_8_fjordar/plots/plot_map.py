
import contextily as cx
import matplotlib as mpl
import matplotlib.pyplot as plt
import cmocean

def plot_map(data_holder, cmap="cmo.thermal"):
    geo_df = data_holder.geo_df
    vmin = geo_df["temp"].min()
    vmax = geo_df["temp"].max()

    if vmin == vmax:
        vmax = vmin + 1

    fig = plt.figure(figsize=(12, 12))

    #### Figure settings ####
    # Define map frame in figure coordinates
    map_left = 0.05
    map_bottom = 0.20
    map_width = 0.60
    map_height = map_width * 3 / 4

    ax = fig.add_axes([map_left, map_bottom, map_width, map_height])

    # Colorbar matches map height exactly
    cax = fig.add_axes([map_left + map_width + 0.03, map_bottom, 0.025, map_height])

    xmin, ymin, xmax, ymax = geo_df.total_bounds

    target_ratio = 4 / 3

    x_center = (xmin + xmax) / 2
    y_center = (ymin + ymax) / 2

    x_range = xmax - xmin
    y_range = ymax - ymin

    if x_range / y_range < target_ratio:
        x_range = y_range * target_ratio
    else:
        y_range = x_range / target_ratio

    padding = 0.05

    x_range *= 1 + 2 * padding
    y_range *= 1 + 2 * padding

    ax.set_xlim(x_center - x_range / 2, x_center + x_range / 2)
    ax.set_ylim(y_center - y_range / 2, y_center + y_range / 2)
    ########

    geo_df.plot(
        ax=ax,
        column="temp",
        cmap=cmap,
        vmin=vmin,
        vmax=vmax,
        markersize=12,
        alpha=0.9,
        legend=False,
    )

    cx.add_basemap(
        ax, source=cx.providers.Esri.WorldGrayCanvas, zoom="auto", attribution_size=5
    )
    ax.set_xlim(x_center - x_range / 2, x_center + x_range / 2)
    ax.set_ylim(y_center - y_range / 2, y_center + y_range / 2)

    ax.set_aspect("equal", adjustable="box")

    sm = mpl.cm.ScalarMappable(
        norm=mpl.colors.Normalize(vmin=vmin, vmax=vmax), cmap=cmap
    )

    cbar = fig.colorbar(sm, cax=cax)
    cbar.set_label("Temperatur (°C)")
    cbar.outline.set_visible(False)
    cbar.ax.tick_params(axis="y", which="both", length=0)

    ax.set_axis_off()
    ax.set_title("Vattentemperatur", fontsize=12)

    # Save
    map_filename = f"map_{data_holder.filename_suffix}.png"
    fig.savefig(data_holder.output / map_filename, dpi=300, bbox_inches="tight")

    return fig
