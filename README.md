# Conway's Game of Life — Layered Architecture & TDD

This project is a Python implementation of **Conway's Game of Life**, developed with a strong focus on **Software Architecture** and **Test-Driven Development (TDD)**.

---

## 🏗️ Architectural Design
The project adheres to the **Separation of Concerns (SoC)** principle, decoupling the system into two distinct layers:

* **Domain Layer (`board.py`)**: Manages the core logic, state, and rules of the Game of Life. [cite_start]It remains entirely agnostic of the user interface [cite: 9-19].
* [cite_start]**UI Layer (`terminal_ui.py`)**: A cross-platform terminal interface responsible for rendering and handling the execution loop [cite: 20-25].

> **Note:** This decoupling ensures scalability, allowing for the future implementation of a Graphical User Interface (GUI) without modifying the core business logic.

---

## 🧪 Quality Assurance (TDD)
Reliability is a priority. [cite_start]The engine was built using **Pytest**, with a test suite that covers [cite: 3-8]:

* [cite_start]**Board Dimensions**: Ensures grid integrity upon initialization[cite: 3].
* **Neighbor Counting**: Validates the core algorithm for cell interaction [cite: 4, 11-14].
* [cite_start]**Evolutionary Patterns**: Verifies complex behaviors like the "Blinker" pattern [cite: 4-5].

---

## 🚀 How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Execute the game
```bash
python terminal_ui.py
```
### 3. Run the test suite
```bash
pytest
```