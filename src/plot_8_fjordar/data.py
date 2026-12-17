from pathlib import Path

import geopandas as gpd
import gpxpy
import pandas as pd


class DataHolder:
    def __init__(
        self,
        folder,
        crop_start: int | None = None,
        crop_end: int | None = None,
        gpx_file=None,
        data_file=None,
    ):
        self.folder = Path(folder)
        self.crop_start = crop_start
        self.crop_end = crop_end

        # Resolve input files (filenames are relative to folder)
        self.load_gpx_data(gpx_file)
        self.load_temp_data(data_file)
        self.match_data_with_timestamps()

        self.output = Path("figures") / self.folder.stem
        self.output.mkdir(parents=True, exist_ok=True)
        self.create_descriptive_file_suffix()

    def load_gpx_data(self, gpx_file):
        self.gpx_file = (
            self.folder / gpx_file if gpx_file else next(self.folder.glob("*.gpx"))
        )
        if not self.gpx_file.is_file():
            raise FileNotFoundError(f"GPX file not found: {gpx_file}")

        if self.gpx_file.suffix.lower() == ".gpx":
            with open(self.gpx_file) as f:
                gpx = gpxpy.parse(f)

            points = [
                (p.time, p.latitude, p.longitude)
                for track in gpx.tracks
                for segment in track.segments
                for p in segment.points
            ]

            self.gpx_df = pd.DataFrame(
                points,
                columns=["time", "lat", "lon"],
            )

        elif self.gpx_file.suffix.lower() == ".xlsx":
            gpx_df_raw = pd.read_excel(
                self.gpx_file,
                usecols=["time", "Lat", "Long"],
            )

            self.gpx_df = gpx_df_raw.rename(
                columns={
                    "Lat": "lat",
                    "Long": "lon",
                }
            )

        else:
            raise ValueError(f"Unsupported track file format: {gpx_file.suffix}")

    def load_temp_data(self, data_file):
        self.csv_file = (
            self.folder / data_file if data_file else next(self.folder.glob("*.csv"))
        )
        if not self.csv_file.is_file():
            raise FileNotFoundError(f"Data file not found: {self.csv_file}")

        self.df = pd.read_csv(self.csv_file, skiprows=21, parse_dates=["time"])

    def create_descriptive_file_suffix(self):
        parts = [
            f"gpx-{self.gpx_file.stem}",
            f"csv-{self.csv_file.stem}",
        ]

        if self.crop_start is not None:
            parts.append(f"cropstart-{self.crop_start}")

        if self.crop_end is not None:
            parts.append(f"cropend-{self.crop_end}")

        self.filename_suffix = "_".join(parts)

        # map_filename = f"map_{filename_suffix}.png"
        # temperature_filename = f"temperature_{filename_suffix}.png"

    def match_data_with_timestamps(self):
        self.df["time"] = pd.to_datetime(self.df["time"], utc=True)
        self.gpx_df["time"] = pd.to_datetime(self.gpx_df["time"], utc=True)

        self.df = pd.merge_asof(
            self.df.sort_values("time"),
            self.gpx_df.sort_values("time"),
            on="time",
            direction="nearest",
        )

        self.df = self.df.dropna(subset=["lat", "lon", "temp"])

        df = self.df.copy()
        decimals = 5

        df["lat_key"] = df["lat"].round(decimals)
        df["lon_key"] = df["lon"].round(decimals)

        grouped = df.groupby(["lat_key", "lon_key"], sort=False)
        df_unique = grouped.first().reset_index()

        if self.crop_start is not None or self.crop_end is not None:
            start = self.crop_start if self.crop_start is not None else 0
            end = len(df_unique) - self.crop_end if self.crop_end is not None else None

            df_unique = df_unique.iloc[start:end].copy()

        self.geo_df = gpd.GeoDataFrame(
            df_unique,
            geometry=gpd.points_from_xy(df_unique["lon"], df_unique["lat"]),
            crs="EPSG:4326",
        ).to_crs(epsg=3857)
