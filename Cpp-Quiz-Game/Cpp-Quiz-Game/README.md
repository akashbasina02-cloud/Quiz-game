# 🎮 C++ Quiz Game

<p align="center"><a href="../../README.md#build-and-run"><img src="../../readme-overview.svg" width="100%" alt="C++ QUIZ GAME: 10 Questions; 07 Regression groups; 17 C++ standard"/></a></p>

[![Run: C++17](https://img.shields.io/badge/Run-C%2B%2B17-16A085?style=for-the-badge)](../../README.md#build-and-run) [![Inspect: main.cpp](https://img.shields.io/badge/Inspect-main.cpp-7C3AED?style=for-the-badge)](main.cpp) [![CI: 7 regression groups](https://img.shields.io/badge/CI-7%20regression%20groups-DB2777?style=for-the-badge)](https://github.com/akashbasina02-cloud/Quiz-game/actions/runs/53114608958)


A console-based **C++ Quiz Game System** built to practice and demonstrate **Object-Oriented Programming (OOP)** concepts. The project also includes a polished terminal interface with progress bars, score visualization, feedback, explanations, and a final performance dashboard.

## ✨ Features

- Interactive C++ / OOP multiple-choice quiz
- Player name input
- Whole-line input validation for answer choices and replay
- Progress bar and score visualization
- Correct / wrong answer feedback
- Answer explanations
- Final score and accuracy dashboard
- Performance level indicator
- Play-again option with completed-attempt history, best and latest score, and improvement
- End-of-round missed-answer review showing your selection, correct answer and explanation
- Windows and ANSI-compatible console color handling (plain output for redirected streams)
- Clean shutdown on end-of-input instead of looping indefinitely

## 🛠️ Technologies Used

- **C++17**
- Object-Oriented Programming
- Standard Template Library (STL)
- `vector`, `shared_ptr`, `string`, `iomanip`, `sstream`
- Console UI and color handling

## 📚 OOP Concepts Demonstrated

| Concept | Where it appears |
|---|---|
| Classes & Objects | `Player`, `Question`, `MCQQuestion`, `Quiz`, `Result` |
| Encapsulation | Private data members with public methods |
| Inheritance | `MCQQuestion : public Question` |
| Polymorphism | Virtual `display()` and overriding |
| Abstraction | Abstract `Question` base class |

## 📂 Project Structure

```text
Cpp-Quiz-Game/
│
├── 📄 README.md
├── 📄 main.cpp
├── 📄 functions.cpp
├── 📄 functions.h
│
├── 📁 data
│   └── 📄 input.txt
│
├── 📁 output
│   └── 📄 sample_output.txt
│
└── 📁 screenshots
    ├── 🖼️ output1.png
    └── 🖼️ output2.png
```

> **Note:** The current implementation is intentionally kept in `main.cpp`. `functions.cpp` and `functions.h` are included as the prepared structure for future modularization.

## ▶️ How to Run

### Windows / MinGW

```bash
g++ -std=c++17 main.cpp -o quiz_game.exe
quiz_game.exe
```

### Linux / macOS

```bash
g++ -std=c++17 main.cpp -o quiz_game
./quiz_game
```

## Automated regression checks

From the repository root, run `python3 test_quiz.py` (requires a C++17 compiler and Python 3 for the test harness only). The actual command-line application is compiled and exercised with seven regression scenarios, including replay, incomplete input, and the original sample.

Completed attempts are stored only in memory; an interrupted game does not affect the session-level results.

## 🖥️ Sample Output

A recorded sample run is available here:

[`output/sample_output.txt`](output/sample_output.txt)

## 📸 Screenshots

The `screenshots` folder contains historical visual captures of the original quiz interface and final results dashboard; the new answer review and session history are not shown in those screenshots.

## 🎯 Project Purpose

This project was created to strengthen C++ programming and OOP skills through an interactive application, while also improving console-based UI design and user experience.

## 👨‍💻 Author

**Akash Basina**
