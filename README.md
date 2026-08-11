# Team-IL-Website

## Overview

This project contains a static device security reference page and Python scripts to generate risk assessment matrix images for medical device threat models.

- `index.html` — main static website for device security, references, and threat details.
- `risk_matrix_creation/` — Python generators for ACCS, BATDOK, and WVSM risk matrices.
- `images/` — source images used by the website, including device images and attack mappings.
- `matrices/` — generated PNG output from the risk matrix scripts.
- `old_files/` — deprecated, earlier iterations of the website.

## Project Structure

- `index.html` — user-facing page for browsing threat references and diagrams.
- `risk_matrix_creation/accsrisk.py` — create the ACCS risk matrix.
- `risk_matrix_creation/batdokrisk.py` — create the BATDOK risk matrix.
- `risk_matrix_creation/wvsmrisk.py` — create the WVSM risk matrix.
- `images/` — layout and diagram assets used in the website.
- `matrices/` — generated risk matrix images for embedding or display.

## Requirements

- Python 3.8+ (recommended 3.11+)
- `matplotlib`

Install dependencies with:

```bash
python -m pip install matplotlib
```

## Generating Risk Matrices

Run one of the scripts from the repository root:

```bash
python risk_matrix_creation/accsrisk.py
python risk_matrix_creation/batdokrisk.py
python risk_matrix_creation/wvsmrisk.py
```

Each script writes its output PNG into the `matrices/` folder.

## Viewing the Website

Open `index.html` in your browser to view the device security suite and embedded matrix visuals.

If you update the matrix images, make sure the page references the correct files in `matrices/`.

## Notes

- The matrix scripts use `pathlib.Path` to resolve the output directory.
- The website is a static HTML/CSS/JS page and does not require a server to preview.
- Keep generated assets in `matrices/` and source images in `images/` for clarity.