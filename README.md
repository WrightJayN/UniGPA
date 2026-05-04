# UniGPA — Web Edition

A browser-based student grade tracker built as a single-page HTML application. Track your modules, calculate your weighted GPA, and monitor your progress toward graduation — all without installing anything.

## Features

- **Password-protected login** with Base64 encoding and a 3-attempt lockout
- **First-time setup wizard** to configure your student profile and password
- **Live dashboard** showing current GPA vs. target, credits obtained, and graduation progress bar
- **Module management** — add, edit, and delete modules with letter-grade picker or percentage input
- **Weighted GPA calculation** — deferred modules are automatically excluded
- **Student report** with a full module breakdown and final GPA
- **Export to PDF** — opens a print-ready report in a new tab
- **Export to CSV** — download your modules or full report as a `.csv` file
- **Import from CSV** — bulk-load modules from a compatible CSV file (with drag-and-drop support)
- **Persistent storage** via `localStorage` — your data survives page refreshes

## Grade Scale

| Percentage | Letter Grade | Grade Points |
|------------|--------------|--------------|
| 90 – 100   | A+           | 4.3          |
| 80 – 89    | A            | 4.0          |
| 75 – 79    | A-           | 3.67         |
| 70 – 74    | B+           | 3.33         |
| 65 – 69    | B            | 3.0          |
| 60 – 64    | B-           | 2.67         |
| 55 – 59    | C+           | 2.33         |
| 50 – 54    | C            | 2.0          |
| 45 – 49    | D+           | 1.67         |
| 40 – 44    | D            | 1.3          |
| 30 – 39    | E            | 0.86         |
| 0 – 29     | U            | 0.0          |

Modules scoring **50% or above** receive a **pass**. Below 50% is a **fail**. Modules marked **deferred** (incomplete coursework) are excluded from GPA calculation.

## Getting Started

No installation or build step required.

1. Download or clone the repository.
2. Open `index.html` in any modern web browser.
3. Complete the first-time setup to create your student profile and password.
4. You're in — the dashboard loads with sample data to get you started.

```
index.html    ← everything lives here; open this in your browser
README.md
```

## Usage Guide

### Login & Security

- You have **3 attempts** to enter the correct password before being locked out.
- To reset your account (clears all data), click **Reset / New Account** on the login screen.
- Your password is stored as a Base64-encoded string in `localStorage`.

### Dashboard

After logging in, the dashboard displays a live summary:

| Field | Description |
|-------|-------------|
| Current GPA | Weighted GPA across all non-deferred modules |
| Target GPA | Your personal academic goal |
| Credits Obtained | Sum of credits from passed modules only |
| Programme | Your degree programme and current semester |
| Graduation Progress | Visual percentage bar toward required credits |

### Managing Modules

Navigate to **Modules** from the dashboard to:

- **Add** a module — enter a name, credits (1–4), and either select a letter grade or enter a percentage directly.
- **Edit** an existing module — update any field; the grade point and letter grade recalculate automatically.
- **Delete** a module — requires confirmation before removal.
- **Export CSV** — downloads all modules in a format compatible with the Python terminal version (`Modules.csv`).
- **Import CSV** — accepts the full column format or a simplified three-column format:

  **Full format:**
  ```
  module_name, module_grade_percentage, module_credits, module_grade_point, module_letter_grade, module_result
  ```

  **Simplified format (grade point, letter grade, and result are auto-calculated):**
  ```
  name, grade_percentage, credits
  ```

  On import, you can choose to **replace** all current modules or **add** the imported modules to the existing list.

### Student Report

Navigate to **View Report** to see a full table of all modules with letter grades, grade points, credits, and pass/fail/deferred status, plus your final weighted GPA.

From the report screen you can:

- **Export PDF** — opens a formatted, print-ready report in a new browser tab.
- **Export CSV** — downloads a combined report file containing both student information and module data.

## Data Storage

All data is saved to your browser's `localStorage` under the following keys:

| Key | Contents |
|-----|----------|
| `unigpa_student` | Student profile (ID, name, programme, semester, credits, target GPA) |
| `unigpa_modules` | Array of all module records |
| `unigpa_password` | Base64-encoded password |
| `unigpa_setup_done` | Flag indicating first-time setup is complete |

Data is saved automatically whenever you make a change and also when you use **Save & Exit** from the dashboard.

> **Note:** `localStorage` is browser- and device-specific. Clearing your browser's site data will erase your UniGPA records. Use the CSV export to back up your modules regularly.

## Sample Data

The app ships with the following defaults for first-time users before any modules are added:

**Student:** Mary P Jane · Computer Network and Security · Semester 2 · Target GPA 3.5 · 120 credits to graduate

| Module | Credits | Score | Grade | Result |
|--------|---------|-------|-------|--------|
| Data Structures | 4 | 85% | A | Pass |
| Web Development | 3 | 72% | B+ | Pass |
| Discrete Math | 4 | 35% | E | Fail |
| Ethics in Tech | 2 | 0% | U | Deferred |

## Browser Compatibility

Tested in modern versions of Chrome, Firefox, Edge, and Safari. No internet connection is required after the initial page load (the Google Fonts stylesheet is the only external dependency).

## Project Background

UniGPA was developed as part of **CNS1001: Contemporary Programming** by:

- Mikhala Bennett
- Jevon McNish
- Sajé Senior
- Jay Wright

The web edition (`index.html`) is a browser-based adaptation of the original Python terminal application. Both versions share the same grade scale, weighted GPA formula, and CSV data format, making it straightforward to transfer data between them.

## Related Files

| File | Description |
|------|-------------|
| `index.html` | The complete web application (this file) |
| `CNS1001_Project2_UniGPA.py` | Original Python terminal version |
| `CNS1001_Project2_UniGPA.md` | README for the Python version |
| `CNS1001_Project2_UniGPA.docx` | Full project report and documentation |
