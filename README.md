# ⚡ Quant Math Trainer (HFT Style)

![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Type](https://img.shields.io/badge/Category-Brain%20Training-orange.svg)

A high-performance mental math trainer designed to simulate the pressure of **quantitative trading interviews** and **fast-paced arithmetic assessments**.

This tool focuses on numerical fluency, rapid decision-making, and precision under time constraints. It mimics the mechanics of industry-standard numerical tests used by top-tier HFT firms and market makers.

---

## 🚀 Key Features

* **Mixed Number Formats**: Seamlessly switches between Integers, Decimals, and Fractions (e.g., `0.75 * 12` vs `(3/4) * 12`) to test mental context switching.
* **Smart Question Generation**: Uses "Reverse Generation" logic to ensure answers are clean and calculable in your head (no infinite repeating decimals).
* **Adversarial Distractors**: The wrong answers aren't random. The engine generates distractors based on common cognitive errors:
    * *Off-by-one errors*
    * *Decimal shifts* (e.g., `2.5` vs `0.25`)
    * *Arithmetic slips*
* **Game Loop & Scoring**: Tracks time (standard 8-minute drills), score, and accuracy.
* **Clean GUI**: Dark-mode interface built with `tkinter` to minimize eye strain and simulate a trading terminal environment.
* **Keyboard Support**: Optimized for Numpad usage to train muscle memory.

## 🛠️ Architecture

The project follows a modular architecture to separate math logic from the presentation layer:

```text
├── main_gui.py           # Entry point. Handles the Tkinter UI and user input.
├── game_loop.py          # "The Brain". Manages state, timer, score, and logic flow.
├── question_generator.py # Math engine. Generates mixed-type equations dynamically.
├── distractor_engine.py  # Adversarial logic. Generates "trap" answers.
└── global_functions.py   # Shared utilities (formatting, cleaning inputs).