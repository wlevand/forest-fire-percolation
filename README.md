# Forest fire percolation

A Python simulation of a forest fire, used to study percolation. 

The project started as a Master's course assignment in 2018. I am now improving the code and extending the project. The original version is saved under the tag [2018-original](https://github.com/wlevand/forest-fire-percolation/tree/2018-original).


## Background

I wrote the first version in 2018 for the course "Selected Topics in General and Quantum Physics" (Вибрані розділи загальної та квантової фізики). I was in the first year of the Master's program in Chemistry and Nanomaterials at the Institute of High Technologies, Taras Shevchenko National University of Kyiv.


## Task

Based on [Exercise 2](https://ethz.ch/content/dam/ethz/special-interest/baug/ifb/ifb-dam/homepage-IfB/Education/bsc_courses/bsc-intro-comphys/documents/ex02.pdf) from the ETH Zurich course "Introduction to Computational Physics" (autumn 2018). In short:

1. Create an N × N grid where each cell contains a tree with probability p.
2. Set the first row on fire. Let the fire spread to neighbouring trees until nothing burns. Check if the fire reached the last row.
3. Repeat with many random forests and different values of p. Measure how often the fire crosses the forest, how fast the fire crosses, and how long the fire lasts. Find the threshold value of p.


## Installation

Requirements:
- Python 3.12 or newer
- [ffmpeg](https://ffmpeg.org/) (saves the mp4)
- [ImageMagick](https://imagemagick.org/) (saves the gif)

On Ubuntu: `sudo apt install ffmpeg imagemagick`

Download the project:

```bash
git clone https://github.com/wlevand/forest-fire-percolation.git
cd forest-fire-percolation
```

### With [uv](https://docs.astral.sh/uv/getting-started/installation/)

```bash
uv sync --locked
```

### Without uv

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## Quick start

Create an animation:

```bash
uv run animation_forest.py    # with uv
python3 animation_forest.py   # without uv
```

Run the simulation for different values of p and plot the results:

```bash
uv run statistics_fires.py    # with uv
python3 statistics_fires.py   # without uv
```

All new files are saved in `output/`.

## Results

![Forest fire animation](original_outputs/fire100_0.47.gif)

More results from 2018 are in [forest_fires.md](forest_fires.md).

