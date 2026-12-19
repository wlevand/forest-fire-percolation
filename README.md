# Forest fire percolation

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