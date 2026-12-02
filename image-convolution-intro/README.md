<div align="center">

# image-convolution-intro

**Introduction to 2D convolution: smoothing, sharpening and edge detection on a real image with OpenCV.**

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge)
![University Project](https://img.shields.io/badge/University-Project-F57C00?style=for-the-badge)

</div>

## Table of Contents

- [About](#about)
- [At a Glance](#at-a-glance)
- [Features](#features)
- [Concepts Applied](#concepts-applied)
- [Kernels](#kernels)
- [Processing Pipeline](#processing-pipeline)
- [How to Run](#how-to-run)
- [Sample Output](#sample-output)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Tech Stack](#tech-stack)

## About

A single script that loads an image, converts it to grayscale and passes it through three convolution kernels. It shows the original and filtered images side by side and saves every result to disk.

This project was developed for the **Systems Analysis** course of my **Systems Engineering** degree.

The learning goal is to see convolution as a system: the grayscale image is the input, the kernel defines the system and the filtered image is the output. It is the first step before the full [image-signal-analysis-app](../image-signal-analysis-app).

> [!NOTE]
> The plot titles and console messages are in Spanish. The texts in this README are shown translated into English.

## At a Glance

| | |
|---|---|
| **Type** | Python script with a Matplotlib figure |
| **Libraries** | OpenCV, NumPy, Matplotlib |
| **Main script** | `convolution_filters.py` |
| **Difficulty** | ★★☆ |
| **Key concepts** | Grayscale conversion, kernels, `cv2.filter2D`, saving images |

## Features

- Loads `images/c.jpg` using paths relative to the script, so it runs from any folder.
- Stops with an error message if the image cannot be loaded.
- Prints the dimensions of the color image and of the grayscale image.
- Applies three kernels to the grayscale image: smoothing, sharpening and edge detection.
- Shows a 2 × 3 figure with the original, grayscale and three filtered images.
- Creates the `results/` folder if needed and saves the four processed images.

## Concepts Applied

- **Color spaces**: OpenCV loads images as BGR; `cv2.cvtColor` converts them to RGB for Matplotlib and to grayscale for filtering.
- **2D convolution**: `cv2.filter2D(imagen_gris, -1, kernel)` slides each kernel over the image and computes a weighted sum of the neighboring pixels.
- **Low-pass filtering**: `kernel_suavizado` averages a 3 × 3 neighborhood, which blurs fine details and noise.
- **High-pass filtering**: `kernel_enfoque` reinforces the center pixel and subtracts its four neighbors, which sharpens details.
- **Edge detection without losing negative values**: the edge kernel is applied with `cv2.CV_32F` and then `cv2.convertScaleAbs`, so both sides of each edge are kept instead of being clipped to 0.
- **File handling with `os`**: `os.path` builds paths from `__file__` and `os.makedirs(..., exist_ok=True)` creates the output folder.

## Kernels

| Variable | Kernel | Effect | Saved as |
|----------|--------|--------|----------|
| `kernel_suavizado` | 3 × 3 matrix of `1/9` | Smoothing (average) | `results/imagen_suavizada.jpg` |
| `kernel_enfoque` | `[[0,-1,0],[-1,5,-1],[0,-1,0]]` | Sharpening | `results/imagen_enfocada.jpg` |
| `kernel_bordes` | `[[-1,-1,-1],[-1,8,-1],[-1,-1,-1]]` | Edge detection (Laplacian, 8 neighbors) | `results/imagen_bordes.jpg` |
| – | – | Grayscale image | `results/imagen_gris.jpg` |

## Processing Pipeline

```mermaid
flowchart TD
    A["cv2.imread<br/>images/c.jpg"] --> B{"Image loaded?"}
    B -->|"No"| E["Print error message"]
    B -->|"Yes"| C["cv2.cvtColor<br/>BGR to RGB and grayscale"]
    C --> K1["filter2D<br/>kernel_suavizado"]
    C --> K2["filter2D<br/>kernel_enfoque"]
    C --> K3["filter2D CV_32F<br/>kernel_bordes<br/>+ convertScaleAbs"]
    K1 --> P["Matplotlib figure 2 x 3"]
    K2 --> P
    K3 --> P
    P --> S["cv2.imwrite<br/>results/"]
```

## How to Run

```bash
cd image-convolution-intro
pip install opencv-python numpy matplotlib
python convolution_filters.py
```

> [!TIP]
> To try another picture, change `"c.jpg"` in `ruta_imagen` to `a.jpg`, `b.jpg` or `d.jpg`, or add your own image to `images/`.

## Sample Output

<details>
<summary><b>Console output</b></summary>

```text
Image loaded successfully.
Image dimensions: (728, 1094, 3)
Grayscale image dimensions: (728, 1094)
Processed images saved in the results folder.
```

A window then shows six panels: **Original image**, **Grayscale**, **Convolution: smoothing**, **Convolution: sharpening** and **Convolution: edges**. The saved results are in [`results/`](./results).

</details>

## Project Structure

```text
image-convolution-intro/
├── convolution_filters.py   # Loads the image, applies the kernels, plots and saves the results
├── images/                  # Sample input images (a.jpg, b.jpg, c.jpg, d.jpg)
└── results/                 # Output images generated by the script
    ├── imagen_gris.jpg
    ├── imagen_suavizada.jpg
    ├── imagen_enfocada.jpg
    └── imagen_bordes.jpg
```

## Requirements

- [Python 3.9+](https://www.python.org/downloads/)
- [OpenCV](https://pypi.org/project/opencv-python/), [NumPy](https://numpy.org/) and [Matplotlib](https://matplotlib.org/)

```bash
git clone https://github.com/XanderiukS/Python-Development-University.git
```

## Tech Stack

| Technology | Use |
|------------|-----|
| Python 3 | Script language |
| OpenCV | Image loading, color conversion, convolution and saving |
| NumPy | Kernel definition |
| Matplotlib | Side-by-side visualization |

---

<div align="center">

Part of [Systems Analysis – University Projects](../README.md)

**Alexander Oliva** · [GitHub](https://github.com/XanderiukS) · [LinkedIn](https://www.linkedin.com/in/alexander-oliva-estrada)

</div>
