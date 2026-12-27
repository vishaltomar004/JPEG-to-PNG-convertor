# JPEG-to-PNG Converter

A lightweight Python command-line tool that converts JPEG images to PNG format using Pillow.

## Features

- Batch converts every file in an input directory
- Creates the output directory automatically when needed
- Preserves each image's original filename with a `.png` extension
- Uses Pillow for image processing

## Prerequisites

- Python 3
- Pillow

Install Pillow with:

```bash
pip install pillow
```

## Usage

Run the converter with the input and output directory paths:

```bash
python JPGtoPNGConverter.py <input-directory> <output-directory>
```

Both directory paths must end with a trailing `/` (for example, `Pokedex/` and `converted/`).

Example:

```bash
python JPGtoPNGConverter.py Pokedex/ converted/
```

This reads the JPEG images from `Pokedex/` and saves the converted PNG files in `converted/`.

## Example Scripts

- `JPGtoPNGConverter.py` — converts all images in a directory
- `images.py` — opens a Pokedex image, applies a blur filter, and saves the result as `blur.png`

Run the blur example from the repository root:

```bash
python images.py
```

## License

No license has been specified for this project.
