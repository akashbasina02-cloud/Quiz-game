# C++ Quiz Game

<p align="center"><a href="#build-and-run"><img src="readme-overview.svg" width="100%" alt="C++ QUIZ GAME: 10 Questions; 10 Regression groups; 17 C++ standard"/></a></p>

[![Try: Quick start](https://img.shields.io/badge/Try-Quick%20start-16A085?style=for-the-badge)](#build-and-run) [![Inspect: View C++ code](https://img.shields.io/badge/Inspect-View%20C%2B%2B%20code-7C3AED?style=for-the-badge)](Cpp-Quiz-Game/Cpp-Quiz-Game/main.cpp) [![CI: Verified run](https://img.shields.io/badge/CI-Verified%20run-DB2777?style=for-the-badge)](https://github.com/akashbasina02-cloud/Quiz-game/actions/runs/53114608958)


**C++17 · Console UI · Object-oriented programming**

[![C++](https://img.shields.io/badge/C%2B%2B-17-00599C?style=for-the-badge&logo=cplusplus)](Cpp-Quiz-Game/Cpp-Quiz-Game/main.cpp) [![Play](https://img.shields.io/badge/Run-Console%20Quiz-16A085?style=for-the-badge)](#build-and-run) [![Documentation](https://img.shields.io/badge/View-Technical%20README-8B5CF6?style=for-the-badge)](Cpp-Quiz-Game/Cpp-Quiz-Game/README.md)

A playable console-based quiz application with ten multiple-choice C++/OOP questions, immediate answer explanations, progress and score visualization, final accuracy, missed-answer review, and session-level best score and improvement across replays. The app is coded in C++17 and uses only the standard library plus platform-specific console handling.

## Design

| Component | Role |
|---|---|
| Player | Name and score |
| Question / MCQQuestion | Abstract base class and polymorphic display |
| QuestionBank | Ten questions and explanations |
| InputValidator | Range and input validation |
| Quiz / Result | Session flow, scoring, dashboard, and missed-answer review |

## Build and run

```bash
cd Cpp-Quiz-Game/Cpp-Quiz-Game
g++ -std=c++17 -Wall -Wextra main.cpp -o quiz_game
./quiz_game
```

On Windows using MinGW, compile with `-o quiz_game.exe` and run `quiz_game.exe`. Choose category 1, answer 1–4, press Enter when prompted, and choose Y or N to replay or exit.

## Optional practice modes

The original ten-question quiz remains the default; these flags add optional functionality without changing the sample input protocol.

```bash
./quiz_game --quick                 # five-question drill
./quiz_game --seed 42               # reproducible randomized question order
./quiz_game --quick --seed 42       # combine options
./quiz_game --history /tmp/quiz-scores.txt  # opt-in local leaderboard
```

Each completed attempt reports elapsed wall-clock time. The leaderboard reads completed attempts from the specified local file, sorts scores from highest to lowest (elapsed time breaks ties), separates five- and ten-question rounds, and skips malformed records. Interrupted rounds are not saved. No file is created by default; `--history` explicitly stores the entered name, raw score, question count, and elapsed milliseconds. Use a local filename outside the repository and do not publish personal score records. The timer measures the full round, including pauses; it does not impose a deadline. Reproducible shuffle order is guaranteed within the same standard-library implementation and seed.

## Regression checks

```bash
python3 test_quiz.py
```

Run this command from the repository root with Python 3 and a C++17 compiler available. The harness builds the actual console executable into a temporary directory with strict compiler warnings, then checks ten black-box regression groups: perfect and mixed scores, missed-answer explanations, reset and progress on replay, interrupted attempts, malformed input, EOF at each interactive prompt, and the original sample file. Python is only a test runner; the application itself remains C++.

The session-end dashboard counts completed attempts, records the highest and most recent score, and shows the score change from the first attempt. Incomplete attempts are excluded. By default this history exists only for the current session; optional local persistence is documented above.

## Screenshots

[![Question screen](Cpp-Quiz-Game/Cpp-Quiz-Game/screenshots/output1.png)](Cpp-Quiz-Game/Cpp-Quiz-Game/screenshots/output1.png)
[![Result dashboard](Cpp-Quiz-Game/Cpp-Quiz-Game/screenshots/output2.png)](Cpp-Quiz-Game/Cpp-Quiz-Game/screenshots/output2.png)

[Sample input](Cpp-Quiz-Game/Cpp-Quiz-Game/data/input.txt) · [Sample output](Cpp-Quiz-Game/Cpp-Quiz-Game/output/sample_output.txt) · [Source](Cpp-Quiz-Game/Cpp-Quiz-Game/main.cpp)

Screenshots and the recorded sample show the original interface before the current review/history improvements.

The implementation is currently in `main.cpp`; `functions.h` and `functions.cpp` are placeholders for future modularization. No database or external dependencies are needed.

Input is validated as a whole line, input streams ending mid-session exit cleanly, and redirected output avoids terminal colors and screen-clearing commands.

[MIT License](LICENSE) · [Project portfolio](https://github.com/akashbasina02-cloud)
