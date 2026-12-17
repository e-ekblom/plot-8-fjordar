import truststore

truststore.inject_into_ssl()

import argparse

import matplotlib.pyplot as plt

from plot_8_fjordar import DataHolder, plot_map, plot_time

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Process GPX and data files")

    parser.add_argument(
        "--folder", type=str, required=True, help="Path to the input folder"
    )

    parser.add_argument(
        "--crop_start", type=int, default=None, help="Start index for cropping"
    )

    parser.add_argument(
        "--crop_end", type=int, default=None, help="End index for cropping"
    )

    parser.add_argument(
        "--gpx_file", type=str, default=None, help="Relative path to GPX file"
    )

    parser.add_argument(
        "--data_file", type=str, default=None, help="Relative path to the data file"
    )

    args = parser.parse_args()

    dh = DataHolder(
        args.folder, args.crop_start, args.crop_end, args.gpx_file, args.data_file
    )
    fig_time = plot_time(dh)
    fig_map = plot_map(dh)

    plt.show()
    plt.close(fig_time)

    plt.show()
    plt.close(fig_map)
