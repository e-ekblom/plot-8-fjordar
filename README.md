# plot-8-fjordar

Creates a map with temperature measurements. 
Input data is a gpx track and temperature measurements, which are matched through time stamps. 
Cropping of the start and end of the data can be applied if necessary due to faulty measurements, see section on input arguments and visualization of the data for cropping.

## Usage

Run the script with default settings:
```bash
uv run main.py --folder path/to/data
```
In the specified folder the script looks for a .gpx file and a .csv file (temperature measurements). 

The script can also be run with optional arguments, in order to specify a different track file and/or measurements file (.xlsx files are also valid).
```bash
--gpx_file track.gpx       # GPX file (default: first .gpx in folder)
--data_file data.csv       # CSV file (default: first .csv in folder)
--crop_start N             # Number of unique positions to remove from start
--crop_end N               # Number of unique positions to remove from end
```
### Cropping the data
The gps tracks and the measurements are matched through their timestamps, and the resulting data has a unique measurement per location. If the cropping arguments are supplied, these are applied to this processed data and not to the raw data. 

A visualization of which measurements are included is created alongside the map-plot when running the script.


## Output

The script generates two figures:
- `map_*.png` – Main temperature map.
- `temperature_*.png` – Supplementary temperature-over-time plot, with markings for the measurements used in the map.

The temperature-over-time plot can be used to identify outliers and determine an appropriate number of positions to crop from the map.

Figures are saved to
```text
figures/<data-folder-name>/
```
and the filenames include the input file names and cropping parameters.