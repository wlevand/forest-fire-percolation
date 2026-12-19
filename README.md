# Forest fire percolation

This is a Master's course project: A Python simulation of a forest fire, used to study percolation.

## Background

I made this project in 2018 for the course "Selected Topics in General and Quantum Physics" (Вибрані розділи загальної та квантової фізики). I was in the first year of the Master's program in Chemistry and Nanomaterials at the Institute of High Technologies, Taras Shevchenko National University of Kyiv.

The task is [Exercise 2](https://ethz.ch/content/dam/ethz/special-interest/baug/ifb/ifb-dam/homepage-IfB/Education/bsc_courses/bsc-intro-comphys/documents/ex02.pdf) from the ETH Zurich course "Introduction to Computational Physics" (402-0809-00L, autumn 2018, Prof. Hans J. Herrmann).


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
uv run animation_forest.py
```

### Without uv

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## Quick start

```bash
python3 animation_forest.py
```
The script runs for about a minute. The mp4 and gif are saved in `output/`.