<div align="center">

# basic-exercises

**Introductory Python console programs for data capture, business rules and discrete-system classification.**

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge)
![University Project](https://img.shields.io/badge/University-Project-F57C00?style=for-the-badge)

</div>

## Table of Contents

- [About](#about)
- [At a Glance](#at-a-glance)
- [Exercises](#exercises)
- [Features](#features)
- [Concepts Applied](#concepts-applied)
- [Discrete Systems Plotted](#discrete-systems-plotted)
- [How to Run](#how-to-run)
- [Sample Output](#sample-output)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Tech Stack](#tech-stack)

## About

A collection of short Python scripts that cover the first topics of the course: reading and validating user input, applying business rules, modeling records with data classes, saving results as JSON and plotting discrete signals.

This project was developed for the **Systems Analysis** course of my **Systems Engineering** degree.

The goal is to practice the basics of Python while connecting them to systems analysis topics: gathering requirements from stakeholders, automating a sales rule and classifying discrete-time systems by their properties.

> [!NOTE]
> The console messages and plot titles are in Spanish. The texts in this README are shown translated into English.

## At a Glance

| | |
|---|---|
| **Type** | Console scripts and a Matplotlib plot |
| **Language** | Python 3 |
| **Main elements** | `Req`, `ValidarClientesDescuentos`, `preguntar()`, `desplazar()` |
| **Difficulty** | ★☆☆ |
| **Key concepts** | Input validation, `dataclass`, JSON, NumPy arrays, discrete systems |

## Exercises

| Script | What it does | Output |
|--------|--------------|--------|
| `hello_world.py` | Prints a greeting | Console text |
| `sales_discount_calculator.py` | Asks for a customer's name, whether they are a frequent customer and the purchase amount, then applies the discount and free-shipping rules | Console summary and `resultado_venta.json` |
| `requirements_collector.py` | Runs a short interview: system name, stakeholders and a number of requirements, each with a type and a MoSCoW priority | Console summary and `requerimientos.json` |
| `discrete_systems_classification.py` | Applies six discrete systems to the signal `x = [1, 2, 3, 4, 5]` and plots each output with `stem` | A 2 × 3 Matplotlib figure |

## Features

- **Sales rules** in `sales_discount_calculator.py`:
  - Purchases over Q500 get free shipping.
  - Frequent customers get a 10 % discount, or 15 % when the purchase is over Q1000.
  - The amount must be a number greater than or equal to 0; the script asks again until it is.
- **Requirements interview** in `requirements_collector.py`:
  - Stakeholders are entered as a comma-separated list and cleaned of blanks.
  - Type: `F` (functional) or `N` (non-functional).
  - Priority: `M` (Must), `S` (Should), `C` (Could) or `W` (Won't).
- **Option validation**: both interactive scripts use a `preguntar()` helper that repeats the question until the answer is one of the allowed options.
- **JSON export** with `json.dump(..., ensure_ascii=False, indent=...)` so accented characters are kept.
- **System classification plot** with one subplot per system, titled with its equation and properties.

## Concepts Applied

- **Data classes**: `Req` and `ValidarClientesDescuentos` use `@dataclass`, and `asdict()` converts them into dictionaries for JSON.
- **Input loops and exceptions**: `while True` loops with `try/except ValueError` reject non-numeric amounts and counts.
- **Dictionaries as lookup tables**: the priority letter is translated with `{"M": "Must", "S": "Should", "C": "Could", "W": "Won't"}`.
- **Entry point guard**: `if __name__ == "__main__": main()`.
- **NumPy vectorized operations**: each system output is computed on the whole array at once (`6 * x`, `x**2`, `n**2 * x`).
- **Signal shifting**: `desplazar(senal, k)` returns `x[n - k]` filling with zeros instead of rotating, so delays and advances behave like finite discrete signals.
- **System properties**: linearity, time invariance, causality and memory.

## Discrete Systems Plotted

`discrete_systems_classification.py` uses `n = 0..4` and `x[n] = [1, 2, 3, 4, 5]`:

| Panel | System | Property shown |
|-------|--------|----------------|
| A | `y[n] = 6x[n]` | Linear, time-invariant, causal |
| B | `y[n] = x[n] + x[n-1]` | Linear, with memory |
| C | `y[n] = x²[n]` | Non-linear |
| D | `y[n] = x[n+2]` | Non-causal |
| E | `y[n] = n²·x[n]` | Time-variant |
| F | `y[n] = x[n] + 5` | Non-linear because of the offset |

```mermaid
flowchart LR
    X["x[n] = 1, 2, 3, 4, 5"] --> D["desplazar()<br/>shift with zeros"]
    X --> S["Six systems<br/>A to F"]
    D --> S
    S --> P["plt.subplots 2 x 3<br/>ax.stem per system"]
    P --> F["Figure: Classification<br/>of Discrete Systems"]
```

## How to Run

```bash
cd basic-exercises
pip install numpy matplotlib     # only needed for the plot

python hello_world.py
python sales_discount_calculator.py
python requirements_collector.py
python discrete_systems_classification.py
```

> [!TIP]
> The JSON files are written to the folder you run the script from. Run the scripts inside `basic-exercises` to keep the generated files together.

## Sample Output

<details>
<summary><b>sales_discount_calculator.py</b></summary>

```text
SALES SYSTEM Systems Analysis
Enter the customer's name: Maria
Is the customer a frequent customer? (S = Yes / N = No): S
Enter the purchase amount: 1200

--- SALE SUMMARY ---
Customer: Maria
Type: IS a frequent customer
Discount applied: 15.0%
Free shipping?: YES
TOTAL TO PAY: Q1020.00

* The data has been saved to 'resultado_venta.json'
```

</details>

<details>
<summary><b>requirements_collector.py</b></summary>

```text
===Interview Test===
1. System/project name: Library
2. Enter the names of the people who will use the system (separated by commas)Librarian, Student
3. How many requirements will you request? (example: 3): 2

 ---- Requirement #1 ----
Type (F = Functional / N = Non-functional): F
Add a clear and brief description: Register book loans
Priority (M=Must, S=Should, C=Could, W=Won't): M

 ---- Requirement #2 ----
Type (F = Functional / N = Non-functional): N
Add a clear and brief description: Respond in under 2 seconds
Priority (M=Must, S=Should, C=Could, W=Won't): S

 * Done. Generated: requerimientos.json
 Requirements summary
 -[Must] (Functional) (Register book loans)
 -[Should] (Non-functional) (Respond in under 2 seconds)
```

Generated `requerimientos.json` (keys as in the code, values translated):

```json
{
  "Sistema": "Library",
  "StakeHolders": ["Librarian", "Student"],
  "requerimientos": [
    { "tipo": "Functional", "descripcion": "Register book loans", "prioridad": "Must" },
    { "tipo": "Non-functional", "descripcion": "Respond in under 2 seconds", "prioridad": "Should" }
  ]
}
```

</details>

## Project Structure

```text
basic-exercises/
├── hello_world.py                       # First program
├── sales_discount_calculator.py         # Discount and free-shipping rules, saves JSON
├── requirements_collector.py            # Requirements interview with MoSCoW priorities
└── discrete_systems_classification.py   # Plot of six discrete systems
```

## Requirements

- [Python 3.9+](https://www.python.org/downloads/)
- [NumPy](https://numpy.org/) and [Matplotlib](https://matplotlib.org/) for `discrete_systems_classification.py`

```bash
git clone https://github.com/XanderiukS/Python-Development-University.git
```

## Tech Stack

| Technology | Use |
|------------|-----|
| Python 3 | Language for all scripts |
| `dataclasses` | Records for sales results and requirements |
| `json` | Saving results to files |
| NumPy | Signal arrays and system operations |
| Matplotlib | Stem plots of the system outputs |

---

<div align="center">

Part of [Systems Analysis – University Projects](../README.md)

**Alexander Oliva** · [GitHub](https://github.com/XanderiukS) · [LinkedIn](https://www.linkedin.com/in/alexander-oliva-estrada)

</div>
