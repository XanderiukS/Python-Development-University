<div align="center">

# Systems Analysis – University Projects

Projects developed for the **Systems Analysis** course of my **Systems Engineering** degree.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)

</div>

## About

This repository collects the Python projects I built for the Systems Analysis course. It starts with console programs that capture and process data, then moves to signals and systems, and ends with an interactive web application that treats images as two-dimensional signals and analyzes them with convolution and the 2D Fourier Transform.

## Projects

| Project | What it does | What I learned |
|---------|--------------|----------------|
| [basic-exercises](./basic-exercises) | Console programs: a sales discount calculator, a requirements collector and a plot that classifies discrete systems | Input validation, `dataclass`, JSON files, NumPy, Matplotlib and system properties |
| [image-convolution-intro](./image-convolution-intro) | Applies smoothing, sharpening and edge-detection kernels to an image and saves the results | 2D convolution, kernels and image processing with OpenCV |
| [image-signal-analysis-app](./image-signal-analysis-app) | Streamlit web app that filters an uploaded image and shows its kernel and frequency spectra | Images as 2D signals, LTI systems, FFT 2D and the convolution theorem |

## How to Run

**Requirements:** [Python 3.9+](https://www.python.org/downloads/) and pip.

```bash
git clone https://github.com/XanderiukS/Python-Development-University.git
cd Python-Development-University/<project-folder>
pip install -r requirements.txt   # or the packages listed in the project README
python <script>.py                # streamlit run app.py for the web app
```

> [!NOTE]
> The programs' interfaces and console messages are in Spanish. Each project README shows them translated into English.

---

<div align="center">

**Alexander Oliva** · [GitHub](https://github.com/XanderiukS) · [LinkedIn](https://www.linkedin.com/in/alexander-oliva-estrada)

</div>
