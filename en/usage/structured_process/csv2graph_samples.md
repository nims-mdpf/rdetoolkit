---
title: csv2graph sample gallery
slug: usage/structured_process/csv2graph_samples
sidebar:
  label: csv2graph samples
---

This page is a sample gallery for checking the main options of the `csv2graph` function and the `rdetoolkit plot` command against real data and output images. If you reproduce the directory layout of a sample, you can run the commands in its section as written. For the list of options and what they mean, see [Plotting CSV files](/rdetoolkit/en/usage/structured_process/csv2graph).

:::note[About the command name]
The command-line examples use `rdetoolkit plot`. The former command name `csv2graph` is a deprecated alias: running it shows a warning, and it will be removed in v2.1. The Python function name `csv2graph` does not change.
:::

You can download each sample's CSV directly from this page. Generated images and scripts are also published where useful.

## Sample 1: Basic overlay only

This minimal sample uses XRD data and `--no-individual` to output only the overlay graph. (To force individual images even for a single series, pass `--individual`.)

### Data overview

This sample uses the data below. It represents XRD data.

```csv
2theta (deg),Intensity (counts)
10.0,204.9671
10.02,198.6174
10.04,206.4769
10.06,215.2303
10.08,197.6585
10.1,197.6586
10.12,215.7921
10.14,207.6743
...
```

- [data.csv](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample1/data.csv)

**Generated Graph**

![Overlay: xrd_sample](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample1/data.png)

### Directory structure

```text
sample1/
├── data.csv
├── data.png
└── sample.py
```

### Examples

Use the tabs below to switch between the Python and CLI examples.

```python title="Python"
# sample.py
from pathlib import Path

from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    csv2graph(
        csv_path=Path("sample1/data.csv"),
        no_individual=True,  # --no-individual
    )
```

```bash title="CLI"
rdetoolkit plot 'sample1/data.csv' --no-individual
```

### Option details

- `no_individual=True`, `--no-individual` : Creates only the overlay image, without individual graphs.

## Sample 2: Log-scale Y axis

This sample uses `--logy` to show diode I–V data on a log scale and sets a title.

### Data overview

This sample uses the data below. It represents the I–V characteristics of a diode.

```csv
Voltage (V),Current (A)
0.0,9.999999999999999e-19
0.0008008008008008008,1.735937164947776e-14
0.0016016016016016017,3.5020091083020285e-14
...
```

**Generated Graph**

![Overlay](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample2/I%E2%80%93V_Curve_of_a_Diode_log_scale.png)

- [data.csv](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample2/data.csv)

### Directory structure

```text
sample2/
├── data.csv
└── sample_log_scale.py
```

### Examples

Use the tabs below to switch between the Python and CLI examples.

```python title="Python"
# sample_log_scale.py
from pathlib import Path

from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    csv2graph(
        csv_path=Path("sample2/data.csv"),
        logy=True,
        title="I–V_Curve_of_a_Diode_(log scale)",
    )
```

```bash title="CLI"
rdetoolkit plot sample2/data.csv \
  --logy \
  --no-individual \
  --title "I–V_Curve_of_a_Diode_(log scale)"
```

### Option details

- `no_individual=True`, `--no-individual` : Creates only the overlay image, without individual graphs.
- `--logy` / `logy=True`: Draws the Y axis on a log scale.

> This gallery has no sample for it, but to draw the X axis on a log scale, use `--logx` / `logx=True`.

## Sample 3: Axis inversion (X/Y)

This sample uses XRD data to show how to invert axes with `--invert-x` and `--invert-y`.

### Data overview

This sample uses the data below. It represents XRD data.

```csv
2theta (deg),Intensity (counts)
10.0,204.9671
10.02,198.6174
10.04,206.4769
10.06,215.2303
10.08,197.6585
10.1,197.6586
10.12,215.7921
10.14,207.6743
...
```

- [data.csv](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample3/data.csv)

**Generated Graph**

![Overlay](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample3/data.png)

### Directory structure

Directory structure before running:

```text
sample3/
├── data.csv
└── sample_invert.py
```

### Inverting the X axis

Use the tabs below to switch between the Python and CLI examples.

```python title="Python"
# sample_invert.py
from pathlib import Path

from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    # invert_x
    csv2graph(
        csv_path=Path("sample3/data.csv"),
        invert_x=True,  # --invert-x
        no_individual=True,  # --no-individual
    )
```

```bash title="CLI"
rdetoolkit plot 'sample3/data.csv' --invert-x --no-individual
```

#### Inverting the Y axis

```python title="Python"
# sample_invert.py
from pathlib import Path
from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    # invert_y
    csv2graph(
        csv_path=Path("sample3/data.csv"),
        invert_y=True,  # --invert-y
        no_individual=True,
    )
```

```bash title="CLI"
rdetoolkit plot 'sample3/data.csv' --invert-y --no-individual
```

### Option details

- `invert_x=True`, `--invert-x` : Flips the X axis of the output image left to right.
- `invert_y=True`, `--invert-y` : Flips the Y axis of the output image upside down.
- `no_individual=True` : Creates only the overlay image, without individual graphs.

## Sample 4: Overlaying multiple X/Y pairs

This sample plots torque data for three joints using several X/Y column pairs, and outputs the overlay and the individual graphs together.

### Data overview

This sample uses the data below. It is a synthetic time series of angle, angular velocity, and torque for three joints (J1–J3), generated from a nearly monotonically increasing angle and a linear model with small noise.

```csv
Phase-U:volt(V),Phase-U:curr(A),Phase-U:power(kW),Phase-V:volt(V),Phase-V:curr(A),Phase-V:power(kW),Phase-W:volt(V),Phase-W:curr(A),Phase-W:power(kW)
230.1,10.02,2.126,231.0,10.11,2.116,229.7,10.15,2.13
230.1,9.94,2.109,231.1,10.26,2.138,229.8,10.06,2.118
230.2,9.83,2.077,231.0,10.09,2.096,229.3,10.05,2.075
230.4,10.14,2.161,231.0,10.27,2.135,229.4,10.27,2.176
...
```

- [data.csv](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample4/data.csv)

**Generated Graph**

![Overlay: 3 Joint Torque vs Angle](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample4/Angle-Dependent-Torque.png)

**Individual Graph 1**

![J1 Torque vs Angle](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample4/Angle-Dependent-Torque_j1.png)

**Individual Graph 2**

![J2 Torque vs Angle](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample4/Angle-Dependent-Torque_j2.png)

**Individual Graph 3**

![J3 Torque vs Angle](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample4/Angle-Dependent-Torque_j3.png)

### Directory structure

Directory structure before running:

```text
sample4/
├── data.csv
└── sample_pair_plot.py
```

### Examples

Use the tabs below to switch between the Python and CLI examples.

```python title="Python"
# sample_pair_plot.py
from pathlib import Path

from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    csv2graph(
        csv_path=Path("sample4/data.csv"),
        mode="overlay",
        x_col=[1, 4, 7],
        y_cols=[0, 3, 6],
        title="Angle-Dependent-Torque",
    )
```

```bash title="CLI"
rdetoolkit plot sample4/data.csv \
    --mode overlay \
    --x-col 1 --x-col 4 --x-col 7 \
    --y-cols 0 --y-cols 3 --y-cols 6 \
    --title "Angle-Dependent-Torque"
```

### Option details

- `--mode overlay`: Selects the mode that overlays all series on one graph (equivalent to x1y1x2y2).
- `  --x-col 1 --x-col 4 --x-col 7`: Specifies three columns for the X axis (0-based, so the 2nd, 5th, and 8th columns). They are paired in order with the Y columns below.
- `--y-cols 0 --y-cols 3 --y-cols 6`: Specifies three columns for the Y axis (the 1st, 4th, and 7th columns). Each pairs with an X column, and they are drawn as three series.
- `--title "Angle-Dependent Torque"`: Sets the graph title and the base name of the output files to "Angle-Dependent Torque".

## Sample 5: One X column with multiple Y series

This example uses Raman spectroscopy data, combines one X column with several Y series, and changes the title.

### Data overview

This sample uses the data below. It represents dummy Raman spectroscopy data. For the horizontal axis `Raman Shift (cm⁻¹)`, it lists the `Intensity (counts)` (spectral intensity) at each measurement position `Pos0` to `Pos10`.

```csv
Raman Shift (cm^-1),Pos0: Intensity (counts),Pos1: Intensity (counts),Pos2: Intensity (counts),Pos3: Intensity (counts),Pos4: Intensity (counts),Pos5: Intensity (counts),Pos6: Intensity (counts),Pos7: Intensity (counts),Pos8: Intensity (counts),Pos9: Intensity (counts),Average: Intensity (counts)
100.0,117.0,124.0,134.0,135.0,111.0,126.0,132.0,116.0,126.0,114.0,124.0
101.551,117.0,126.0,106.0,138.0,110.0,127.0,134.0,146.0,134.0,116.0,125.0
103.102,126.0,139.0,110.0,150.0,119.0,134.0,128.0,128.0,116.0,141.0,129.0
104.652,100.0,108.0,90.0,119.0,118.0,145.0,106.0,117.0,144.0,117.0,116.0
106.203,102.0,87.0,114.0,125.0,117.0,108.0,112.0,117.0,133.0,136.0,115.0
...
```

- [data.csv](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample5/data.csv)

**Overlay Graph**

![Overlay: raman](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample5/data.png)

### Directory structure

Directory structure before running:

```text
sample5/
├── data.csv
└── sample_custom_title.py
```

### Examples

Use the tabs below to switch between the Python and CLI examples.

```python title="Python"
# sample_custom_title.py
from pathlib import Path

from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    csv2graph(
        csv_path=Path("sample5/data.csv"),
        mode="overlay",
        x_col=[1, 4, 7],
        y_cols=[0, 3, 6],
        title="Angle-Dependent-Torque",
    )
```

```bash title="CLI"
rdetoolkit plot sample5/data.csv \
  --x-col 0 \
  --y-cols 1 --y-cols 2 --y-cols 3 --y-cols 4 --y-cols 5 \
  --no-individual
  --title "Angle-Dependent-Torque"
```

### Option details

- `--x-col 0`: The column for the X axis. If you specify only one, it is paired automatically with every Y column that follows.
- `--y-cols 1 … 5`: The Y series to draw (5 columns), given as 0-based column numbers.
- `--no-individual`: Outputs only the overlay plot. Suppresses the individual PNG files.
- `--title`: Custom graph title

## Sample 6: Limiting legend entries

This sample uses Raman spectroscopy data and `--max-legend-items` to limit the number of legend entries.

### Data overview

This sample uses the data below. It represents dummy Raman spectroscopy data. For the horizontal axis `Raman Shift (cm⁻¹)`, it lists the `Intensity (counts)` (spectral intensity) at each measurement position `Pos0` to `Pos10`.

```
Raman Shift (cm^-1),Pos0: Intensity (counts),Pos1: Intensity (counts),Pos2: Intensity (counts),Pos3: Intensity (counts),Pos4: Intensity (counts),Pos5: Intensity (counts),Pos6: Intensity (counts),Pos7: Intensity (counts),Pos8: Intensity (counts),Pos9: Intensity (counts),Average: Intensity (counts)
100.0,117.0,124.0,134.0,135.0,111.0,126.0,132.0,116.0,126.0,114.0,124.0
101.551,117.0,126.0,106.0,138.0,110.0,127.0,134.0,146.0,134.0,116.0,125.0
103.102,126.0,139.0,110.0,150.0,119.0,134.0,128.0,128.0,116.0,141.0,129.0
104.652,100.0,108.0,90.0,119.0,118.0,145.0,106.0,117.0,144.0,117.0,116.0
106.203,102.0,87.0,114.0,125.0,117.0,108.0,112.0,117.0,133.0,136.0,115.0
...
```

- [data.csv](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample6/data.csv)

**Generated Graph**

![Overlay: raman_max_legend_items](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample6/data.png)

### Directory structure

Directory structure before running:

```text
sample6/
├── data.csv
└── sample_max_legend_items.py
```

### Examples

Use the tabs below to switch between the Python and CLI examples.

```python title="Python"
# sample_max_legend_items.py
from pathlib import Path

from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    csv2graph(
        "sample6/data.csv",
        x_col=0,
        y_cols=[1, 2, 3, 4, 5],
        no_individual=True,
        max_legend_items=3,
    )
```

```bash title="CLI"
rdetoolkit plot sample6/data.csv \
  --x-col 0 \
  --y-cols 1 --y-cols 2 --y-cols 3 --y-cols 4 --y-cols 5 \
  --no-individual \
  --max-legend-items 3
```

### Option details

- `--x-col 0` uses column 0 for the X axis. Write it once, and it is paired automatically with every Y column that follows.
- `--y-cols …` specifies five series, columns 1 to 5.
- `--no-individual` generates only the overlay PNG and skips the individual PNG files.
- `--max-legend-items 3` limits the legend to 3 entries (if there are more, the legend is hidden).

## Sample 7: Multi-channel charge/discharge overlay

This advanced example handles charge/discharge state labels in several columns, colors each series by its direction column, and changes `--output-dir`.

> The sample does not include generated images. Run the code to get the output.

### Data overview

This sample uses the data below. It represents dummy charge/discharge data.

```
state_ch1,time_ch1[s],step_index_ch1,current_ch1[A],capacity_ch1[mAh],voltage_ch1[V],state_ch2,time_ch2[s],step_index_ch2,current_ch2[A],capacity_ch2[mAh],voltage_ch2[V],state_ch3,time_ch3[s],step_index_ch3,current_ch3[A],capacity_ch3[mAh],voltage_ch3[V],state_ch4,time_ch4[s],step_index_ch4,current_ch4[A],capacity_ch4[mAh],voltage_ch4[V],state_ch5,time_ch5[s],step_index_ch5,current_ch5[A],capacity_ch5[mAh],voltage_ch5[V],state_ch6,time_ch6[s],step_index_ch6,current_ch6[A],capacity_ch6[mAh],voltage_ch6[V]
Charge,0.0,1,1.0248357076505616,0.0,3.1464269673816196,Discharge,0.0,1,-0.9246489863932321,0.0,3.26398992423171,Discharge,0.0,1,-0.9703987550711959,0.0,3.301646178292083,Discharge,0.0,1,-0.8373920481516945,0.0,3.2405780651132403,Discharge,0.0,1,-1.0452295606856536,0.0,3.289520156004168,Discharge,0.0,1,-1.1267131011336096,0.0,3.2782242976855556
Charge,2.0,1,0.9930867849414408,0.5693531709169787,3.1401720080365,Discharge,2.0,1,-0.9528697682537017,0.0,3.2612743372332664,Discharge,2.0,1,-1.079386898465995,0.0,3.3142719992060634,Discharge,2.0,1,-0.9061484473317185,0.0,3.2529616227280664,Discharge,2.0,1,-0.9533585647953902,0.0,3.2768224979535368,Discharge,2.0,1,-1.0899924167596289,0.0,3.27788892249149
...
```

- [data.csv](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample7/data.csv)


### Examples

Use the tabs below to switch between the Python and CLI examples.

```python title="Python"
from pathlib import Path

from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    csv2graph(
        Path("sample7/data.csv"),
        x_col=[1, 7, 13, 19, 25, 31],
        y_cols=[5, 11, 17, 23, 29, 35],
        direction_cols=[0, 6, 12, 18, 24, 30],
        max_legend_items=5,
        title="Charge_Rest_Discharge",
        output_dir=Path("./custom_output"),
    )
```

```bash title="CLI"
rdetoolkit plot sample7/data.csv \
  --x-col 1 --x-col 7 --x-col 13 --x-col 19 --x-col 25 --x-col 31 \
  --y-cols 5 --y-cols 11 --y-cols 17 --y-cols 23 --y-cols 29 --y-cols 35 \
  --direction-cols 0 --direction-cols 6 --direction-cols 12 \
  --direction-cols 18 --direction-cols 24 --direction-cols 30 \
  --logx --logy --max-legend-items 5 \
  --title "Charge_Rest_Discharge" \
  --output-dir ./custom_output
```

### Option details

- `--output-dir ./custom_output`
  - The directory where the generated PNG files are saved (the HTML destination is set separately by `--html-output-dir`). Without it, they go to the same folder as the input CSV. Here, everything is output to ./custom_output.
- `--title "Charge_Rest_Discharge"`
  - Sets the graph title and the base name of the output files (`Charge_Rest_Discharge.png` and so on).
- `--mode overlay`
  - The mode that overlays all series on one graph. It is the same as x1y1x2y2 in the old CLI and pairs multiple X/Y columns one to one.
- `--x-col 1` `--x-col 7 … 31`
  - Lists the column numbers for the horizontal axis (0-based). There are 6 series here, and columns 1, 7, 13, …, 31 are used as their X axes. In the CLI, repeat the option once per column.
- `--y-cols 5 --y-cols 11 … 35`
  - The column numbers for the vertical axis. Specify 6 of them in the same order as X; columns 5, 11, 17, …, 35 are drawn as the Y series. x_col and y_cols pair by position.
- `--direction-cols 0`, `--direction-cols 6 … 30`
  - Specifies the "direction" column for each Y series. Columns 0, 6, 12, …, 30 are assumed to hold state labels such as Charge / Discharge, and line colors and segments change per value. To specify a different direction column for each series, repeat this option as many times as there are Y series.
- `--max-legend-items 5`
  - The maximum number of legend entries. When the legend has more entries than this value, the whole legend is hidden. This keeps the plot readable when there are many directions or series.

## Sample 8: Supplementary information next to the legend

An example with Raman spectroscopy data that uses `--legend-info` to add meta information near the legend.

### Data overview

This represents dummy Raman spectroscopy data. For the horizontal axis `Raman Shift (cm⁻¹)`, it lists the `Intensity (counts)` (spectral intensity) at each measurement position `Pos0` to `Pos10`.

```
Raman Shift (cm^-1),Pos0: Intensity (counts),Pos1: Intensity (counts),Pos2: Intensity (counts),Pos3: Intensity (counts),Pos4: Intensity (counts),Pos5: Intensity (counts),Pos6: Intensity (counts),Pos7: Intensity (counts),Pos8: Intensity (counts),Pos9: Intensity (counts),Average: Intensity (counts)
100.0,117.0,124.0,134.0,135.0,111.0,126.0,132.0,116.0,126.0,114.0,124.0
101.551,117.0,126.0,106.0,138.0,110.0,127.0,134.0,146.0,134.0,116.0,125.0
103.102,126.0,139.0,110.0,150.0,119.0,134.0,128.0,128.0,116.0,141.0,129.0
104.652,100.0,108.0,90.0,119.0,118.0,145.0,106.0,117.0,144.0,117.0,116.0
106.203,102.0,87.0,114.0,125.0,117.0,108.0,112.0,117.0,133.0,136.0,115.0
...
```

- [data.csv](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample8/data.csv)

**Generated Graph**

![Overlay: raman_max_legend_items](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample8/sample_legend_info.png)

### Directory structure

Directory structure before running:

```text
sample8/
├── data.csv
└── sample_legend_info.py
```

### Examples

```python title="Python"
# sample_legend_info.py
from pathlib import Path
from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    csv2graph(
        csv_path=Path("sample8/data.csv"),
        title="sample_legend_info",
        legend_info="Sample: Raman Map\nLaser: 532 nm",
        no_individual=True,
    )
```

```bash title="CLI"
rdetoolkit plot sample8/data.csv \
  --title "sample_legend_info" \
  --legend-info "Sample: Raman Map\nLaser: 532 nm" \
  --no-individual
```

### Option details
- `legend_info`: Adds any text near the legend frame (or at the upper right). Use `\n` for line breaks.
- `no_individual=True`: Generates only the overlay image and skips the individual plots.

## Sample 9: Displaying grid lines

This sample enables `--grid` on XRD data to make the graph easier to read.

### Data overview

This sample uses XRD intensity data to show the grid line option.

```csv
2theta (deg),Intensity (counts)
10.0,204.9671
10.02,198.6174
...
```

- [data.csv](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample9/data.csv)

**Generated Graph**

![Overlay: raman_max_legend_items](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample9/data.png)

### Directory structure

Directory structure before running:

```text
sample9/
├── cmd.md
├── data.csv
└── sample_grid.py
```

### Examples

```python title="Python"
# sample_grid.py
from pathlib import Path
from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    csv2graph(
        csv_path=Path("sample9/data.csv"),
        grid=True,                # --grid
        no_individual=True,
    )
```

```bash title="CLI"
rdetoolkit plot sample9/data.csv \
  --grid \
  --no-individual
```

### Option details

- `grid=True`, `--grid` : Shows horizontal and vertical grid lines on the plot. This makes peak positions and values easier to read.
- `no_individual=True` : Generates only the overlay image, without individual graphs.

## Sample 10: Narrowing the display range (xlim/ylim)

This example sets `--xlim` and `--ylim` on XRD data to zoom in on the area around a peak.

### Data overview

This sample uses XRD intensity data to show how to narrow the display range with `--xlim` / `--ylim`.

```csv
2theta (deg),Intensity (counts)
10.0,204.9671
10.02,198.6174
...
```

- [data.csv](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample10/data.csv)

**Generated Graph**

![Overlay: raman_max_legend_items](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample10/data.png)

### Directory structure

Directory structure before running:

```text
sample10/
├── cmd.md
├── data.csv
└── sample_lim.py
```

### Examples

```python title="Python"
# sample_lim.py
from pathlib import Path
from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    csv2graph(
        csv_path=Path("sample10/data.csv"),
        xlim=(15, 30),     # --xlim 15 30
        ylim=(180, 240),   # --ylim 180 240
        no_individual=True,
    )
```

```bash title="CLI"
rdetoolkit plot sample10/data.csv \
  --xlim 15 30 \
  --ylim 180 240 \
  --no-individual
```

### Option details

- `--xlim <min> <max>`, `xlim=(<min>, <max>)` : Sets the display range of the X axis (in the same unit as the CSV X column). The example shows only 2θ from 15° to 30°.
- `--ylim <min> <max>`, `ylim=(<min>, <max>)` : Sets the display range of the Y axis (in the same unit as the vertical-axis column). The example shows only intensities from 180 to 240 counts.
- `--no-individual` : Outputs only the overlay image, without individual graphs.

Narrowing the display range lets you zoom in on details near a peak and makes the plot easier to read without the noise.

You can also fix only one side. In Python, set one side of the range to `None`. On the CLI, use `--xmin`, `--xmax`, `--ymin`, and `--ymax`. The next example sets the lower limit of the X axis to 15 and leaves the upper limit automatic. Setting `--xlim` and `--xmin` together on the same axis is a usage error (exit code 2).

```python title="Python"
csv2graph(
    csv_path=Path("sample10/data.csv"),
    xlim=(15, None),   # --xmin 15
    no_individual=True,
)
```

```bash title="CLI"
rdetoolkit plot sample10/data.csv --xmin 15 --no-individual
```

## Sample 11: Separate output directories for the overlay and individual images

An example that uses `--main-image-dir` and `--output-dir` to save the overlay image and the individual images in different folders.

### Data overview

This sample uses XRD intensity data to show how to save the overlay image and the individual images in separate directories.

```csv
2theta (deg),Intensity (counts)
10.0,204.9671
10.02,198.6174
...
```

- [data.csv](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample11/data.csv)

**Overlay Graph**

![Overlay: main](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample11/main_image/data.png)

**Individual Graph**

<img src="/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample11/other_image/data_intensity_(counts).png" alt="Overlay: other" width="700" />

### Directory structure

```bash
$ ls -l sample11/
total 472
-rw-r--r--@ 1 user  staff  44132 10 26 23:33 data.csv
-rw-r--r--@ 1 user  staff    290 10 27 12:46 switch_output_directory.py
```

### Examples

```python title="Python"
# sample11/switch_output_directory.py
from pathlib import Path
from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    csv2graph(
        csv_path=Path("sample11/data.csv"),
        main_image_dir=Path("sample11/main_image"),   # --main-image-dir
        output_dir=Path("sample11/other_image"),      # --output-dir
    )
```

```bash title="CLI"
rdetoolkit plot sample11/data.csv \
  --main-image-dir sample11/main_image \
  --output-dir sample11/other_image
```

### Result and output file structure

```text
sample11/
├── data.csv
├── main_image # overlay image output directory
│   └── data.png
├── other_image # individual image output directory
│   └── data_intensity_(counts).png
└── switch_output_directory.py
```

### Option details

- `--main-image-dir` : Sets the directory where the overlay image is saved. By default, it is the same as `--output-dir`.
- `--output-dir` : Sets the directory where the individual plots (one PNG per series) are saved. If omitted, they are created in the same folder as the input CSV. The HTML output destination is set by `--html-output-dir`, not `--output-dir`. If omitted, it is the same folder as the input CSV.

Splitting the overlay and individual images into separate folders makes it easier to keep the overview figure for reports apart from the detailed figures for analysis.

## Sample 12: Enabling Plotly HTML output

This sample uses `--html` to generate interactive Plotly HTML.

### Data overview

This sample uses XRD intensity data to show the `--html` option, which enables interactive HTML output with Plotly.

```csv
2theta (deg),Intensity (counts)
10.0,204.9671
10.02,198.6174
...
```

- [data.csv](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample12/data.csv)

**Individual Graph**

![Overlay: png](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample12/data.png)

### Directory structure

```text
sample12/
├── data.csv
└── output_html.py
```

### Examples

```python title="Python"
from pathlib import Path
from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    csv2graph(
        csv_path=Path("sample12/data.csv"),
        html=True,                 # --html
        output_dir=Path("plots"),
        no_individual=True,
    )
```

```bash title="CLI"
rdetoolkit plot sample12/data.csv \
  --output-dir plots \
  --html \
  --no-individual
```

### Directory after running

```text
sample12/
├── data.csv
├── data.html # generated (HTML goes next to the CSV by default)
├── output_html.py
└── plots/
    └── data.png # generated
```

### Option details

- `--html` : Outputs an interactive HTML file (`*.html`) built with Plotly. Open the generated HTML in a browser to zoom and see hover details with the mouse.
- `--no-individual` : Skips the individual plots and generates only the overlay plot. (By default, the HTML is saved to the same location as the CSV. Specify `--html-output-dir` if needed.)

Interactive output requires the Plotly library. If it is not installed, you get an error like this:

```bash
ImportError: Plotly is required for HTML output but is not installed. Install it with: pip install plotly
🔥 Unexpected error: Plotly is required for HTML output but is not installed. Install it with: pip install plotly
Aborted!
```

## Sample 13: Choosing a legend placement policy (legend_policy)

This sample uses dummy data with 12 series and 3 series to compare how legend placement changes with each `legend_policy` value (`legacy` / `auto` / `inside` / `outside_right` / `outside_bottom` / `hide`). For option details, see the "Legend placement policy" section of [Plotting CSV files](/rdetoolkit/en/usage/structured_process/csv2graph).

With `outside_right` / `outside_bottom`, the plot area is not shrunk to make room for the legend. Instead, the canvas grows to fit the legend. The graph itself keeps its drawing size even with many series.

### Data overview

This sample uses `data.csv` with 12 series and `data_few.csv` with 3 series. Both are monotonically increasing dummy series.

```csv
x,series_01,series_02,series_03,series_04,series_05,series_06,series_07,series_08,series_09,series_10,series_11,series_12
0,0.0,0.4,1.0,1.5,1.9,2.4,3.0,3.5,4.0,4.5,5.0,5.5
1,0.6,1.2,1.6,2.1,2.6,3.1,3.6,4.1,4.6,5.1,5.7,6.1
...
```

- [data.csv](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample14/data.csv) (12 series)
- [data_few.csv](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample14/data_few.csv) (3 series)

### Preparation: Generating the dummy data

You can download the CSV files from the links above. To generate them yourself, run the script below. (The data and graphs on this page were generated with this script.)

```python title="Python"
# make_data.py
# Generate dummy CSV files for the legend_policy samples.
# data.csv: 12 increasing series / data_few.csv: 3 increasing series
from pathlib import Path

import numpy as np

BASE = Path(__file__).parent
RNG = np.random.default_rng(42)


def make_series_csv(path: Path, columns: list[str], offsets: list[float], slopes: list[float]) -> None:
    x = np.arange(11)
    header = ",".join(["x", *columns])
    lines = [header]
    for xi in x:
        values = [
            offset + slope * xi + RNG.normal(0, 0.05)
            for offset, slope in zip(offsets, slopes)
        ]
        lines.append(",".join([str(xi), *[f"{v:.1f}" for v in values]]))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    make_series_csv(
        BASE / "data.csv",
        columns=[f"series_{i:02d}" for i in range(1, 13)],
        offsets=[0.5 * i for i in range(12)],
        slopes=[0.6] * 12,
    )
    make_series_csv(
        BASE / "data_few.csv",
        columns=["series_alpha", "series_beta", "series_gamma"],
        offsets=[0.0, 1.0, 2.0],
        slopes=[0.8, 0.8, 0.8],
    )
    print("generated: data.csv, data_few.csv")
```

```bash title="Run command"
python sample14/make_data.py
```

### Directory structure

```text
sample14/
├── data.csv
├── data_few.csv
├── make_data.py
└── sample_legend_policy.py
```

Running the bundled [sample_legend_policy.py](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample14/sample_legend_policy.py) generates the PNG files for all of the cases below at once. The rest of this section runs each case on its own.

### Case 1: legacy (previous behavior)

This is the default when `legend_policy` is not specified. The previous legend control through `legend_loc` and `max_legend_items` is kept, and the legend is drawn inside the plot area.

**Generated Graph**

![legacy_many](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample14/legacy_many.png)

**Python**

```python
from pathlib import Path
from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    csv2graph(
        csv_path=Path("sample14/data.csv"),
        output_dir=Path("sample14"),
        x_col="x",
        no_individual=True,
        grid=True,
        title="legacy_many",
        legend_policy="legacy",
        legend_loc="upper right",
        max_legend_items=30,
    )
```

**CLI**

```bash
rdetoolkit plot sample14/data.csv \
  --output-dir sample14 \
  --x-col x \
  --no-individual --grid \
  --title legacy_many \
  --legend-policy legacy \
  --legend-loc "upper right" \
  --max-legend-items 30
```

### Case 2: auto × 3 series (shown inside the plot)

`auto` chooses the placement from the number of legend entries. Three series is at or below `legend_outside_threshold` (default 8), so the legend is placed inside the plot area (inside).

**Generated Graph**

![auto_inside_few](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample14/auto_inside_few.png)

**Python**

```python
from pathlib import Path
from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    csv2graph(
        csv_path=Path("sample14/data_few.csv"),
        output_dir=Path("sample14"),
        x_col="x",
        no_individual=True,
        grid=True,
        title="auto_inside_few",
        legend_policy="auto",
        legend_outside_threshold=8,
        max_legend_items=20,
    )
```

**CLI**

```bash
rdetoolkit plot sample14/data_few.csv \
  --output-dir sample14 \
  --x-col x \
  --no-individual --grid \
  --title auto_inside_few \
  --legend-policy auto \
  --legend-outside-threshold 8 \
  --max-legend-items 20
```

### Case 3: auto × 12 series (switches to outside right)

Twelve series exceeds `legend_outside_threshold=8`, so `auto` moves the legend outside to the right (outside_right) automatically. The plot area keeps its size, and the canvas grows to the right.

**Generated Graph**

![auto_outside_right_many](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample14/auto_outside_right_many.png)

**Python**

```python
from pathlib import Path
from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    csv2graph(
        csv_path=Path("sample14/data.csv"),
        output_dir=Path("sample14"),
        x_col="x",
        no_individual=True,
        grid=True,
        title="auto_outside_right_many",
        legend_policy="auto",
        legend_outside_threshold=8,
        max_legend_items=30,
    )
```

**CLI**

```bash
rdetoolkit plot sample14/data.csv \
  --output-dir sample14 \
  --x-col x \
  --no-individual --grid \
  --title auto_outside_right_many \
  --legend-policy auto \
  --legend-outside-threshold 8 \
  --max-legend-items 30
```

### Case 4: Forcing outside_right

The legend is always placed outside the plot on the right, regardless of the number of entries.

**Generated Graph**

![outside_right_many](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample14/outside_right_many.png)

**Python**

```python
from pathlib import Path
from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    csv2graph(
        csv_path=Path("sample14/data.csv"),
        output_dir=Path("sample14"),
        x_col="x",
        no_individual=True,
        grid=True,
        title="outside_right_many",
        legend_policy="outside_right",
        max_legend_items=30,
    )
```

**CLI**

```bash
rdetoolkit plot sample14/data.csv \
  --output-dir sample14 \
  --x-col x \
  --no-individual --grid \
  --title outside_right_many \
  --legend-policy outside_right \
  --max-legend-items 30
```

### Case 5: outside_bottom + legend_ncol=4

The legend is placed below the graph in 4 columns. The number of rows follows automatically from `columns = legend_ncol` (12 entries ÷ 4 columns = 3 rows).

**Generated Graph**

![outside_bottom_many](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample14/outside_bottom_many.png)

**Python**

```python
from pathlib import Path
from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    csv2graph(
        csv_path=Path("sample14/data.csv"),
        output_dir=Path("sample14"),
        x_col="x",
        no_individual=True,
        grid=True,
        title="outside_bottom_many",
        legend_policy="outside_bottom",
        legend_ncol=4,
        max_legend_items=30,
    )
```

**CLI**

```bash
rdetoolkit plot sample14/data.csv \
  --output-dir sample14 \
  --x-col x \
  --no-individual --grid \
  --title outside_bottom_many \
  --legend-policy outside_bottom \
  --legend-ncol 4 \
  --max-legend-items 30
```

### Case 6: hide (no legend)

**Generated Graph**

![hide_many](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample14/hide_many.png)

**Python**

```python
from pathlib import Path
from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    csv2graph(
        csv_path=Path("sample14/data.csv"),
        output_dir=Path("sample14"),
        x_col="x",
        no_individual=True,
        grid=True,
        title="hide_many",
        legend_policy="hide",
        max_legend_items=30,
    )
```

**CLI**

```bash
rdetoolkit plot sample14/data.csv \
  --output-dir sample14 \
  --x-col x \
  --no-individual --grid \
  --title hide_many \
  --legend-policy hide \
  --max-legend-items 30
```

### Case 7: auto × exceeding max_legend_items (hidden automatically)

If you set `max_legend_items=5` for 12 series, the limit is exceeded and `auto` hides the legend.

**Generated Graph**

![auto_hide_over_max](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample14/auto_hide_over_max.png)

**Python**

```python
from pathlib import Path
from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    csv2graph(
        csv_path=Path("sample14/data.csv"),
        output_dir=Path("sample14"),
        x_col="x",
        no_individual=True,
        grid=True,
        title="auto_hide_over_max",
        legend_policy="auto",
        legend_outside_threshold=8,
        max_legend_items=5,
    )
```

**CLI**

```bash
rdetoolkit plot sample14/data.csv \
  --output-dir sample14 \
  --x-col x \
  --no-individual --grid \
  --title auto_hide_over_max \
  --legend-policy auto \
  --legend-outside-threshold 8 \
  --max-legend-items 5
```

### Option details

- `legend_policy`, `--legend-policy` : The legend placement policy. Choose from `legacy` (default, previous behavior) / `auto` (chosen automatically by the number of entries) / `inside` / `outside_right` / `outside_bottom` / `hide`.
- `legend_outside_threshold`, `--legend-outside-threshold` : The number of entries at which `auto` switches from inside the plot to outside right (default 8; it switches when the count exceeds this value).
- `legend_ncol`, `--legend-ncol` : The number of legend columns for `outside_bottom` (3 columns if not specified).
- `max_legend_items`, `--max-legend-items` : The maximum number of legend entries. If exceeded, the legend is hidden (this also applies to explicit policies other than `auto`).
- `x_col="x"`, `--x-col x` : Specifies the X-axis column by name. If `y_cols` is omitted, all remaining columns become Y series.

## Sample 14: Dense legends with 30+ series and automatic placement

This sample uses dummy data with 32 series to check placement control when there are a great many legend entries. With `legend_bottom_threshold` (default 21), `auto` places the legend below the graph automatically at 21 entries or more.

In every case, **the graph itself (the plot area) keeps its size**, and the canvas grows to fit the legend. The legend is never cut off in the saved PNG/SVG.

### Data overview

The data is 32 straight-line series. Each series is exactly reproduced by `series_i(x) = i + 0.1 × x` (x = 0 to 10).

```csv
x,series_01,series_02,...,series_32
0,1.0,2.0,3.0,...,32.0
1,1.1,2.1,3.1,...,32.1
...
```

- [data.csv](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample15/data.csv) (32 series)

### Preparation: Generating the dummy data

The script below generates the same CSV as the published data.

```python title="Python"
# make_data.py
# Generate a dummy CSV with 32 series for dense-legend samples.
# Each series is a straight line: series_i(x) = i + 0.1 * x  (x = 0..10)
from pathlib import Path

BASE = Path(__file__).parent

if __name__ == "__main__":
    columns = [f"series_{i:02d}" for i in range(1, 33)]
    lines = [",".join(["x", *columns])]
    for x in range(11):
        values = [i + 0.1 * x for i in range(1, 33)]
        lines.append(",".join([str(x), *[f"{v:.1f}" for v in values]]))
    (BASE / "data.csv").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("generated: data.csv")
```

```bash title="Run command"
python sample15/make_data.py
```

### Directory structure

```text
sample15/
├── data.csv
├── make_data.py
└── sample_dense_legend.py
```

Running the bundled [sample_dense_legend.py](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample15/sample_dense_legend.py) generates the PNG files for all of the cases below at once.

### Case 1: Default auto behavior (21 or more entries → bottom)

Thirty-two series is at or above the default `legend_bottom_threshold=21`, so `auto` places the legend below the graph. The default is 3 columns; set `legend_ncol=8` to compress it to 4 rows.

**Generated Graph (default ncol of 3)**

![auto_32_outside_bottom_default](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample15/auto_32_outside_bottom_default.png)

**Generated Graph (legend_ncol=8)**

![auto_32_outside_bottom_ncol8](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample15/auto_32_outside_bottom_ncol8.png)

**Python**

```python
from pathlib import Path
from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    csv2graph(
        csv_path=Path("sample15/data.csv"),
        output_dir=Path("sample15"),
        x_col="x",
        no_individual=True,
        grid=True,
        title="auto_32_outside_bottom_default",
        legend_policy="auto",
        legend_outside_threshold=8,
        max_legend_items=40,
        # legend_ncol=8,  # for 8 columns (4 rows)
    )
```

**CLI**

```bash
rdetoolkit plot sample15/data.csv \
  --output-dir sample15 \
  --x-col x \
  --no-individual --grid \
  --title auto_32_outside_bottom_default \
  --legend-policy auto \
  --legend-outside-threshold 8 \
  --max-legend-items 40
  # --legend-ncol 8  # for 8 columns (4 rows)
```

### Case 2: Disabling the bottom switch and placing the legend outside right

Setting `legend_bottom_threshold=None` (`--legend-bottom-threshold 0` in the CLI) disables the automatic switch to the bottom, and the legend is placed outside right (outside_right) as before. Even a tall legend with 32 entries is not cut off, because the canvas also grows vertically.

**Generated Graph**

![auto_32_outside_right](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample15/auto_32_outside_right.png)

**Python**

```python
from pathlib import Path
from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    csv2graph(
        csv_path=Path("sample15/data.csv"),
        output_dir=Path("sample15"),
        x_col="x",
        no_individual=True,
        grid=True,
        title="auto_32_outside_right",
        legend_policy="auto",
        legend_outside_threshold=8,
        legend_bottom_threshold=None,
        max_legend_items=40,
    )
```

**CLI**

```bash
rdetoolkit plot sample15/data.csv \
  --output-dir sample15 \
  --x-col x \
  --no-individual --grid \
  --title auto_32_outside_right \
  --legend-policy auto \
  --legend-outside-threshold 8 \
  --legend-bottom-threshold 0 \
  --max-legend-items 40
```

### Case 3: Boundary behavior of legend_outside_threshold

The switch to outside right happens when the count **exceeds** the threshold. For 32 series, a threshold of 32 keeps the legend inside, and 31 switches it outside right. (The bottom switch is disabled for this check.)

> The graph for threshold 32 (still inside) shows 32 entries that do not fit inside the plot and overflow. It is included as a real example of why `inside`-style placement should not be used with many series.

**Threshold 32 (stays inside)**

![auto_32_inside_boundary_threshold_32](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample15/auto_32_inside_boundary_threshold_32.png)

**Threshold 31 (switches to outside right)**

![auto_32_outside_right_boundary_threshold_31](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample15/auto_32_outside_right_boundary_threshold_31.png)

**Python**

```python
from pathlib import Path
from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    for threshold in (32, 31):
        csv2graph(
            csv_path=Path("sample15/data.csv"),
            output_dir=Path("sample15"),
            x_col="x",
            no_individual=True,
            grid=True,
            title=f"auto_32_boundary_threshold_{threshold}",
            legend_policy="auto",
            legend_outside_threshold=threshold,
            legend_bottom_threshold=None,
            max_legend_items=40,
        )
```

**CLI**

```bash
rdetoolkit plot sample15/data.csv \
  --output-dir sample15 \
  --x-col x \
  --no-individual --grid \
  --title auto_32_boundary_threshold_32 \
  --legend-policy auto \
  --legend-outside-threshold 32 \
  --legend-bottom-threshold 0 \
  --max-legend-items 40
```

### Case 4: Boundary behavior of legend_bottom_threshold

The switch to the bottom happens when the count is **at or above** the threshold. For 32 series, a threshold of 32 moves the legend to the bottom, and 33 places it outside right.

**Threshold 32 (switches to bottom)**

![auto_32_bottom_boundary_threshold_32](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample15/auto_32_bottom_boundary_threshold_32.png)

**Threshold 33 (stays outside right)**

![auto_32_right_boundary_bottom_threshold_33](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample15/auto_32_right_boundary_bottom_threshold_33.png)

**Python**

```python
from pathlib import Path
from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    for bottom_threshold in (32, 33):
        csv2graph(
            csv_path=Path("sample15/data.csv"),
            output_dir=Path("sample15"),
            x_col="x",
            no_individual=True,
            grid=True,
            title=f"auto_32_bottom_boundary_{bottom_threshold}",
            legend_policy="auto",
            legend_outside_threshold=8,
            legend_bottom_threshold=bottom_threshold,
            max_legend_items=40,
        )
```

**CLI**

```bash
rdetoolkit plot sample15/data.csv \
  --output-dir sample15 \
  --x-col x \
  --no-individual --grid \
  --title auto_32_bottom_boundary_32 \
  --legend-policy auto \
  --legend-outside-threshold 8 \
  --legend-bottom-threshold 32 \
  --max-legend-items 40
```

### Case 5: Forcing the placement (outside_right / outside_bottom)

This example sets the placement explicitly instead of using `auto`. With `outside_bottom`, `legend_ncol` controls the number of columns (and therefore the number of rows).

**outside_right**

![outside_right_32](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample15/outside_right_32.png)

**outside_bottom + ncol=8**

![outside_bottom_32_ncol8](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample15/outside_bottom_32_ncol8.png)

**outside_bottom + ncol=4**

![outside_bottom_32_ncol4](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample15/outside_bottom_32_ncol4.png)

**Python**

```python
from pathlib import Path
from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    csv2graph(
        csv_path=Path("sample15/data.csv"),
        output_dir=Path("sample15"),
        x_col="x",
        no_individual=True,
        grid=True,
        title="outside_bottom_32_ncol8",
        legend_policy="outside_bottom",
        legend_ncol=8,
        max_legend_items=40,
    )
```

**CLI**

```bash
rdetoolkit plot sample15/data.csv \
  --output-dir sample15 \
  --x-col x \
  --no-individual --grid \
  --title outside_bottom_32_ncol8 \
  --legend-policy outside_bottom \
  --legend-ncol 8 \
  --max-legend-items 40
```

### Case 6: No legend (hide / exceeding max_legend_items)

These cases are an explicit `hide`, and 32 series exceeding `max_legend_items=30` so that the legend is hidden automatically. The output images are equivalent.

**Explicit hide**

![hide_32](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample15/hide_32.png)

**auto × exceeding max_legend_items**

![auto_32_hide_over_max_30](/rdetoolkit/blume-assets/content/usage/structured_process/csv2graph_samples/sample15/auto_32_hide_over_max_30.png)

**Python**

```python
from pathlib import Path
from rdetoolkit.graph import csv2graph

if __name__ == "__main__":
    csv2graph(
        csv_path=Path("sample15/data.csv"),
        output_dir=Path("sample15"),
        x_col="x",
        no_individual=True,
        grid=True,
        title="hide_32",
        legend_policy="hide",
        max_legend_items=40,
    )
```

**CLI**

```bash
rdetoolkit plot sample15/data.csv \
  --output-dir sample15 \
  --x-col x \
  --no-individual --grid \
  --title hide_32 \
  --legend-policy hide \
  --max-legend-items 40
```

### Option details

- `legend_bottom_threshold`, `--legend-bottom-threshold` : The number of entries at which `auto` switches to placement at the bottom (default 21; it switches when the count is **at or above** this value). To disable it, pass `None` in Python, or `0` or less in the CLI.
- `legend_outside_threshold`, `--legend-outside-threshold` : The threshold at which `auto` switches to placement outside right (it switches when the count **exceeds** this value). With the default values (8 / 21), the placement is "1 to 8 entries → inside, 9 to 20 entries → outside_right, 21 or more → outside_bottom".
- `legend_ncol`, `--legend-ncol` : The number of columns for placement at the bottom. The number of rows is the number of entries ÷ the number of columns (32 entries ÷ 8 columns = 4 rows).
- With outside placement, the canvas grows while the plot area keeps its size, so the graph itself is not squashed even with many series.
