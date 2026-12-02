<div align="center">

# image-signal-analysis-app

**SIGMA Vision: an interactive Streamlit app that treats images as 2D signals and filters as LTI systems.**

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.58-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-4.13-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-2.5-013243?style=for-the-badge&logo=numpy&logoColor=white)
![University Project](https://img.shields.io/badge/University-Project-F57C00?style=for-the-badge)

</div>

## Table of Contents

- [About](#about)
- [At a Glance](#at-a-glance)
- [Features](#features)
- [Available Filters](#available-filters)
- [Concepts Applied](#concepts-applied)
- [Architecture](#architecture)
- [How to Run](#how-to-run)
- [Example](#example)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Tech Stack](#tech-stack)

## About

SIGMA Vision is a web application where the user uploads an image and watches how it changes when it passes through different filters. It explains each step with the language of signals and systems: the grayscale image is the input signal `x(m, n)`, the kernel is the impulse response `h(m, n)` of an LTI system, and the filtered image is the output `y(m, n) = x(m, n) * h(m, n)`.

This project was developed for the **Systems Analysis** course of my **Systems Engineering** degree as a team project. The original repository is [DQUANC/proyecto-senales](https://github.com/DQUANC/proyecto-senales); this copy is kept here as part of my coursework portfolio.

The learning goal is to connect convolution in the spatial domain with multiplication in the frequency domain, showing both views of the same filter side by side.

> [!NOTE]
> The interface is in Spanish. The texts in this README are shown translated into English.

## At a Glance

| | |
|---|---|
| **Type** | Web application (Streamlit) |
| **Framework** | Streamlit, OpenCV, NumPy, Matplotlib |
| **Entry point** | `app.py` |
| **Package** | `procesamiento` (`filtros`, `fourier`, `utils`) |
| **Difficulty** | ★★★ |
| **Key concepts** | 2D signals, LTI systems, convolution, FFT 2D, convolution theorem |

## Features

- **Image upload** of JPG, JPEG or PNG files up to 10 MB, processed in memory without writing files to disk.
- **Input view**: the original color image next to its grayscale version, the signal `x(m, n)` that is filtered.
- **Filter selection** in the sidebar by category (Low-pass, High-pass, Edge detection), with sliders for kernel size (3 to 15, odd) and sigma (0.1 to 5.0) when the filter uses them.
- **Three-column view**: input image, kernel heatmap with its values written in each cell (kernels up to 9 × 9), and the filtered output.
- **Download** of the filtered image as `sigma_vision_<filter>.png`.
- **Frequency analysis**: log-magnitude spectra of the input `FFT{x(m,n)}`, the kernel `FFT{h(m,n)}` and the output `FFT{y(m,n)}`, with the DC component marked at the center.
- **Explanations** in expandable sections: why an image is a signal, what the selected filter does, and the convolution theorem, with LaTeX equations.
- **Block diagram** at the end summarizing the system: `x(m, n) → h(m, n) → y(m, n)`.

## Available Filters

| Category | Filter (UI) | Function | Kernel key |
|----------|-------------|----------|------------|
| Low-pass | Smoothing (average) | `aplicar_suavizado` | `suavizado` |
| Low-pass | Gaussian | `aplicar_blur_gaussiano` | `gaussiano` |
| High-pass | Sharpening | `aplicar_enfoque` | `enfoque` |
| Edge detection | Edges (Laplacian, 8 neighbors) | `detectar_bordes` | `bordes` |
| Edge detection | Horizontal Sobel | `aplicar_sobel_horizontal` | `sobel_x` |
| Edge detection | Vertical Sobel | `aplicar_sobel_vertical` | `sobel_y` |
| Edge detection | Laplacian (4 neighbors) | `aplicar_laplaciano` | `laplaciano` |

## Concepts Applied

- **Images as 2D discrete signals**: each pixel `x(m, n)` is an amplitude between 0 and 255 indexed by row and column.
- **LTI systems and convolution**: every filter is a fixed kernel applied with `cv2.filter2D`, `cv2.GaussianBlur`, `cv2.Sobel` or `cv2.Laplacian`.
- **Impulse response**: `obtener_kernel()` returns the kernel array for each filter so the UI can draw `h(m, n)`; the Gaussian kernel is built as the outer product of `cv2.getGaussianKernel`.
- **Keeping negative responses**: edge filters compute in `CV_32F` or `CV_64F` and use `cv2.convertScaleAbs` so the dark side of each edge is not clipped.
- **2D Fourier Transform**: `calcular_fft2d()` uses `np.fft.fft2` and `np.fft.fftshift` to center the low frequencies.
- **Log-magnitude spectrum**: `espectro_log()` computes `log(1 + |F(u, v)|)` and normalizes it to `[0, 255]`.
- **Frequency response of the kernel**: `app.py` zero-pads the kernel to the image size and applies `ifftshift` before the FFT, so `H(u, v)` is comparable with `X(u, v)` and `Y(u, v)`.
- **Convolution theorem**: `y = x * h` in space is equivalent to `Y(u, v) = X(u, v) · H(u, v)` in frequency.
- **In-memory processing**: `bytes_a_imagen()` decodes the upload with `cv2.imdecode`, and `validar_imagen()` checks that the result is a valid array.
- **Session state**: images, the selected filter and the spectra are kept in `st.session_state`.

## Architecture

```mermaid
flowchart LR
    U["User uploads<br/>JPG / PNG"] --> APP["app.py<br/>Streamlit UI"]
    APP --> UT["procesamiento/utils.py<br/>bytes_a_imagen<br/>validar_imagen<br/>convertir_a_grises<br/>convertir_a_rgb"]
    APP --> FI["procesamiento/filtros.py<br/>7 filter functions<br/>obtener_kernel"]
    APP --> FO["procesamiento/fourier.py<br/>calcular_fft2d<br/>espectro_log<br/>calcular_espectro"]
    FI --> V["Input / kernel / output<br/>three columns"]
    FO --> S["X, H and Y spectra<br/>three columns"]
    V --> D["Download PNG"]
```

```mermaid
flowchart TD
    A["Upload image"] --> B{"Larger than 10 MB?"}
    B -->|"Yes"| E1["Show size error"]
    B -->|"No"| C{"Decoded correctly?"}
    C -->|"No"| E2["Show format error"]
    C -->|"Yes"| D["Show original and grayscale"]
    D --> F["Choose category and filter<br/>in the sidebar"]
    F --> G["Apply filter and draw kernel heatmap"]
    G --> H["Compute FFT of x, h and y"]
    H --> I["Show spectra and convolution theorem"]
    I --> J["Block diagram x to h to y"]
```

## How to Run

```bash
cd image-signal-analysis-app

# Optional: create and activate a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # Linux / macOS

pip install -r requirements.txt
streamlit run app.py
```

The app opens in the browser at `http://localhost:8501`.

> [!TIP]
> `.streamlit/config.toml` sets the light theme and the primary color, so the app looks the same on every machine.

## Example

![SIGMA Vision screenshot](docs/capturas/image.png)

<details>
<summary><b>Example session</b></summary>

```text
1. Upload a photo (example: landscape.jpg)
   -> "Image loaded successfully — Dimensions: 1094 × 728 pixels"

2. "Your image, seen as a signal"
   Original image | In grayscale (the signal x(m, n))

3. Sidebar: Category = Low-pass, Filter = Gaussian,
   Kernel size = 5, Sigma (σ) = 1.0

4. "Apply a filter and see the result"
   Original image | Filter kernel (5×5 heatmap) | Result
   [Download result — Gaussian] -> sigma_vision_gaussiano.png

5. "The same filter, seen in frequencies"
   Original spectrum | Filter response | Resulting spectrum
   The Gaussian keeps the center of the spectrum (low frequencies)
   and attenuates the periphery (high frequencies).

6. "The complete system"
   x(m, n) -> h(m, n) -> y(m, n)
```

</details>

## Project Structure

```text
image-signal-analysis-app/
├── app.py                    # Streamlit interface (entry point)
├── procesamiento/
│   ├── __init__.py           # Package exports
│   ├── filtros.py            # Convolution filters and obtener_kernel
│   ├── fourier.py            # FFT 2D and log-magnitude spectrum
│   └── utils.py              # In-memory decoding, color conversion, validation
├── SIGMA_Vision/
│   ├── clase1_convolucion.py # First class exercise with three kernels
│   └── imagenes/             # Sample images
├── docs/                     # Technical document, architecture, plans and screenshot
├── .streamlit/
│   └── config.toml           # Streamlit theme
└── requirements.txt          # streamlit, numpy, opencv-python-headless, matplotlib
```

## Requirements

- [Python 3.9+](https://www.python.org/downloads/)
- pip
- The packages in [`requirements.txt`](./requirements.txt)

```bash
git clone https://github.com/XanderiukS/Python-Development-University.git
```

## Tech Stack

| Technology | Use |
|------------|-----|
| Python 3 | Language |
| Streamlit | Web interface, widgets, session state and download button |
| OpenCV (headless) | Decoding, color conversion and filtering |
| NumPy | Kernels, FFT 2D and zero-padding |
| Matplotlib | Kernel heatmaps and spectrum plots |

---

<div align="center">

Part of [Systems Analysis – University Projects](../README.md)

**Alexander Oliva** · [GitHub](https://github.com/XanderiukS) · [LinkedIn](https://www.linkedin.com/in/alexander-oliva-estrada)

</div>
