# Real-Time HFT Execution Engine & Dashboard

A low-latency trading simulation engine that demonstrates Inter-Process Communication (IPC) between a C++ execution layer and a Python visualization dashboard.

## 🚀 Project Overview
This project simulates a High-Frequency Trading (HFT) environment where:
1.  **C++ Backend (`algo_strategy.cpp`):** Acts as the exchange and strategy engine. It generates synthetic market data (Random Walk), calculates Moving Averages (SMA), and executes trades based on crossover logic.
2.  **Python Frontend (`dashboard.py`):** Acts as the trader's terminal. It spawns the C++ process, reads the data stream via Standard Output Pipes, and renders live financial charts using `Matplotlib`.

## 🛠 Tech Stack
* **Core Logic:** C++ (STL, Random, Chrono) for sub-millisecond execution simulation.
* **Visualization:** Python (Matplotlib Animation) for 100ms refresh rate charting.
* **Architecture:** OS Pipes (`subprocess`) for IPC.
* **Risk Management:** Real-time P&L tracking and Max Drawdown calculation.

## 📸 Demo
<img width="1201" height="866" alt="Image" src="https://github.com/user-attachments/assets/4c1877eb-3726-49d2-a08f-c85118bbfe66" />

## ⚙️ How It Works
The system follows a standard Producer-Consumer architecture:
* **Producer (C++):**
    * Generates Tick Data (Price).
    * Computes Fast (10) and Slow (30) SMAs.
    * Outputs: `Price | FastMA | SlowMA | Signal | Equity`
* **Consumer (Python):**
    * Parses the stdout stream.
    * Updates the Order Book visualizer.
    * Calculates "Max Drawdown" dynamically.

## 💻 How to Run
**Prerequisites:**
* `g++` compiler
* Python 3.x
* `matplotlib` library (`pip install matplotlib`)

**Steps:**
1.  Clone the repository:
    ```bash
    git clone [https://github.com/YOUR_USERNAME/HFT-Simulation-Engine.git](https://github.com/YOUR_USERNAME/HFT-Simulation-Engine.git)
    cd HFT-Simulation-Engine
    ```
2.  Run the Dashboard (This automatically compiles the C++ code):
    ```bash
    python3 dashboard.py
    ```
3.  **Controls:**
    * Press `SPACE` to Pause/Resume the simulation for analysis.

## 📈 Strategy Logic
The bot uses a Momentum Crossover strategy:
* **BUY:** When Fast MA (10-period) crosses *above* Slow MA (30-period).
* **SELL:** When Fast MA crosses *below* Slow MA.
* **Risk Control:** Tracks available cash and holdings to ensure valid execution.

---
*Created by Atharv Pratap Singh Chauhan*
