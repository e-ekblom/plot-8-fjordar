
import matplotlib.pyplot as plt


def plot_time(data_holder):
    fig_time, ax_time = plt.subplots(figsize=(12, 4))

    # All temperature measurements
    time_df = data_holder.df.sort_values("time")

    ax_time.scatter(
        time_df["time"],
        time_df["temp"],
        color="#1764AD",
        marker="o",
        s=22,
        alpha=0.4,
        label="All measurements",
        zorder=2,
    )

    # Unique locations (same values as used in map)
    unique_time_df = data_holder.geo_df.sort_values("time")

    ax_time.scatter(
        unique_time_df["time"],
        unique_time_df["temp"],
        color="#D94332",
        marker="o",
        s=10,
        alpha=1,
        edgecolors="black",
        linewidths=0.5,
        label="Unique locations (map values)",
        zorder=3,
    )

    ax_time.set_xlabel("Tid")
    ax_time.set_ylabel("Temperatur (°C)")
    ax_time.set_title("Vattentemperatur över tid")

    ax_time.grid(True, linestyle="--", alpha=0.3)

    ax_time.legend(frameon=False)

    fig_time.autofmt_xdate()
    fig_time.tight_layout()

    temperature_filename = f"temperature_{data_holder.filename_suffix}.png"
    fig_time.savefig(
        data_holder.output / temperature_filename, dpi=300, bbox_inches="tight"
    )

    return fig_time
