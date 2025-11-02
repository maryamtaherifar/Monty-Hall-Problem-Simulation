# 🎯 Monty Hall Problem Simulation

![Image](assets/README_header.jpg)

This project is an interactive **Streamlit** web app that simulates the famous **Monty Hall problem** — a probability puzzle based on a TV game show.
It visually demonstrates the difference in win probabilities between **switching** and **not switching** the chosen door.

---

## 🧠 What Is the Monty Hall Problem?

The Monty Hall problem involves three doors:
- Behind **one** door is a **car (the prize)** 🏎️
- Behind the **other two** are **goats** 🐐

You pick one door.
Then, the host opens **one of the remaining doors** that hides a goat.
Now, you can either:
- **Keep** your original choice 🚪
- **Switch** to the other unopened door 🔁

🎲 The counterintuitive answer:
You **double your chances** by switching doors!

---

## ⚙️ Features

- 📈 Real-time charts showing win percentages for both strategies
- ⏳ Animated progress bar during simulation
- 📊 Adjustable number of simulations (1–100,000)
- 🧮 Backend simulation logic implemented in pure Python
- 🌐 Built with Streamlit for an interactive and intuitive UI

---

## 🗂️ Project Structure

```bash
Monty-Hall-Problem-Simulation/
│
├── assets/
│ └── image.jpg # Header image for the Streamlit app
│
├── src/
│ ├── main.py # Core logic of the Monty Hall simulation
│ ├── app.py # Streamlit application
│ ├── test.ipynb # Optional notebook for testing
│ └── pycache/ # Compiled files
│
├── README.md
└── requirements.txt
```


---

## 🚀 How to Run

### ▶️ Option 1: Run in Terminal (Command Line Interface)

You can run the simulation in the terminal to view text-based results.

```bash
# Clone the repository
git clone https://github.com/maryamtaherifar/Monty-Hall-Problem-Simulation.git

# Navigate to the project folder
cd Monty-Hall-Problem-Simulation/src

# Run the Python script
python main.py
```
Then enter the number of repetitions when prompted.
You’ll get an output like this:

```yaml
The winning percent if you change your choice: 66.21
And if you keep your choice: 33.79
```

### 💻 Option 2: Run as Interactive Dashboard (Streamlit App)

You can also visualize the simulation results with real-time charts.

```bash
# Clone the repository
git clone https://github.com/maryamtaherifar/Monty-Hall-Problem-Simulation.git

# Install the required libraries
pip install -r requirements.txt

# Navigate to the project folder
cd Monty-Hall-Problem-Simulation/src

# Run the Streamlit app
streamlit run app.py
```

After running the command, Streamlit will open a local web server (usually at:
👉 http://localhost:8501
)

You’ll see two live charts showing:

- Win percentage without switching

- Win percentage with switching