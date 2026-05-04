# Student Grade Tracker

A terminal-based student grade management system built in Python. Designed for students to track their modules, grades, and GPA progress toward graduation.

## Features

- Password-protected login with Base64 encoding
- Add, update, and delete modules
- Automatic letter grade and grade point calculation
- Weighted GPA calculation (deferred modules excluded)
- Credit progress tracking toward graduation
- Persistent storage via CSV files
- Student information management

## Requirements

Python 3.10 or higher. No third-party packages required — all dependencies are Python standard library.

## Installation

Clone or download the project files, then ensure the following files are in the same directory:

```
project.py
Modules.csv      # auto-generated on first save
Student.csv      # auto-generated on first save
pswd.txt         # auto-generated on first run
```

## Usage

Run the program from the terminal:

```bash
python project.py
```

On first launch you will be prompted to create a password. On subsequent runs, enter your password to access the dashboard.

## Login

The login screen is shared for all users. You have **3 attempts** before the program exits.

To reset your password, delete `pswd.txt` and relaunch the program.

## Dashboard

After login the dashboard displays a live summary:

| Field | Description |
|---|---|
| Student Name & Programme | Loaded from `Student.csv` |
| Current GPA | Weighted GPA across non-deferred modules |
| Target GPA | Your personal GPA goal |
| Credits Obtained | Sum of credits from passed modules |
| Credits Needed to Graduate | Your programme's graduation threshold |
| Progress Bar | Visual percentage toward graduation |

From the dashboard you can:

1. **Update student information** — edit ID, name, programme, semester, credit target, GPA target
2. **Manage student modules** — add, update, or delete modules
3. **View student report** — tabular summary of all modules and final GPA
4. **Exit** — saves all data to CSV before closing

## Grade Scale

| Percentage | Letter Grade | Grade Points |
|---|---|---|
| 90 – 100 | A+ | 4.3 |
| 80 – 89 | A | 4.0 |
| 75 – 79 | A- | 3.67 |
| 70 – 74 | B+ | 3.33 |
| 65 – 69 | B | 3.0 |
| 60 – 64 | B- | 2.67 |
| 55 – 59 | C+ | 2.33 |
| 50 – 54 | C | 2.0 |
| 45 – 49 | D+ | 1.67 |
| 40 – 44 | D | 1.3 |
| 30 – 39 | E | 0.86 |
| 0 – 29 | U | 0.0 |

Modules scoring **50% or above** are awarded a **pass**. Below 50% is a **fail**. Modules with incomplete coursework are marked **deferred** and excluded from GPA calculation.

## Data Storage

| File | Contents |
|---|---|
| `Modules.csv` | One row per module — name, percentage, credits, grade point, letter grade, result |
| `Student.csv` | One row — student ID, name, programme, semester, required credits, target GPA |
| `pswd.txt` | Base64-encoded password |

Data is saved automatically when you exit via option 4 on the dashboard.

## Sample Data

The program ships with the following defaults when no CSV files are present:

**Student:** Mary P Jane · Computer Network and Security · Semester 2 · Target GPA 3.5 · 120 credits to graduate

| Module | Credits | Score | Grade | Result |
|---|---|---|---|---|
| Data Structures | 4 | 85% | A | Pass |
| Web Development | 3 | 72% | B+ | Pass |
| Discrete Math | 4 | 35% | E | Fail |
| Ethics in Tech | 2 | 0% | U | Deferred |
