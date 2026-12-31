# C++ Quiz Game

**C++17 · Console UI · Object-oriented programming**

[![C++](https://img.shields.io/badge/C%2B%2B-17-00599C?style=for-the-badge&logo=cplusplus)](Cpp-Quiz-Game/Cpp-Quiz-Game/main.cpp) [![Play](https://img.shields.io/badge/Run-Console%20Quiz-16A085?style=for-the-badge)](#build-and-run) [![Documentation](https://img.shields.io/badge/View-Technical%20README-8B5CF6?style=for-the-badge)](Cpp-Quiz-Game/Cpp-Quiz-Game/README.md)

A playable console-based quiz application with ten multiple-choice C++/OOP questions, immediate answer explanations, progress and score visualization, final accuracy and replay. The app is coded in C++17 and uses only the standard library plus platform-specific console handling.

## Design

| Component | Role |
|---|---|
| Player | Name and score |
| Question / MCQQuestion | Abstract base class and polymorphic display |
| QuestionBank | Ten questions and explanations |
| InputValidator | Range and input validation |
| Quiz / Result | Session flow, scoring and dashboard |

## Build and run

```bash
cd Cpp-Quiz-Game/Cpp-Quiz-Game
g++ -std=c++17 -Wall -Wextra main.cpp -o quiz_game
./quiz_game
```

On Windows using MinGW, compile with `-o quiz_game.exe` and run `quiz_game.exe`. Choose category 1, answer 1–4, press Enter when prompted, and choose Y or N to replay or exit.

## Screenshots

[![Question screen](Cpp-Quiz-Game/Cpp-Quiz-Game/screenshots/output1.png)](Cpp-Quiz-Game/Cpp-Quiz-Game/screenshots/output1.png)
[![Result dashboard](Cpp-Quiz-Game/Cpp-Quiz-Game/screenshots/output2.png)](Cpp-Quiz-Game/Cpp-Quiz-Game/screenshots/output2.png)

[Sample input](Cpp-Quiz-Game/Cpp-Quiz-Game/data/input.txt) · [Sample output](Cpp-Quiz-Game/Cpp-Quiz-Game/output/sample_output.txt) · [Source](Cpp-Quiz-Game/Cpp-Quiz-Game/main.cpp)

The implementation is currently in `main.cpp`; `functions.h` and `functions.cpp` are placeholders for future modularization. No database or external dependencies are needed.

Input is validated as a whole line, input streams ending mid-session exit cleanly, and redirected output avoids terminal colors and screen-clearing commands.

[MIT License](LICENSE) · [Project portfolio](https://github.com/akashbasina02-cloud)
