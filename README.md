# Student Notes Manager

A simple, responsive study-notes web app built with HTML, CSS, JavaScript, Python Flask, and SQLite. Students can add a note with a title, subject, and description, browse saved notes, and delete notes they no longer need.

## Features

- Add notes with a title, subject, and description.
- Save notes in a local SQLite database (`database.db`).
- View saved notes in newest-first order.
- Delete a note after confirming the action.
- Validate required fields in the browser and again on the server.
- Responsive layout for desktop and mobile.
- The database and `notes` table are created automatically the first time the app starts.

## Technologies

- HTML5, CSS3, JavaScript
- Python 3 and Flask
- SQLite
- Git and GitHub

## Project structure

```text
Student-Notes-Manager/
├── app.py
├── database.db          # created automatically the first time the app runs
├── requirements.txt
├── README.md
├── .gitignore
├── screenshots/
│   ├── add-note.png
│   └── view-notes.png
├── static/
│   ├── script.js
│   └── style.css
└── templates/
    ├── index.html       # Add Notes page
    └── notes.html       # View Notes page
```

## Requirements

- Python 3.9 or newer
- `pip`
- A web browser

## Installation and run

1. Download or clone this repository and open a terminal in the project folder.
2. (Recommended) Create and activate a virtual environment:

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   **Windows PowerShell**
   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. Install Flask:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the app:
   ```bash
   python app.py
   ```
5. Open <http://127.0.0.1:5000> in your browser. Use **Add a note** and **My notes** in the navigation to switch between the two pages.
6. Stop the development server with `Ctrl+C` in the terminal.

The app creates `database.db` beside `app.py` automatically. Notes stay on the computer/environment where the app is running; this starter does not include accounts, cloud hosting, or multi-user access.

## Database structure

The `notes` table is initialized in `app.py` and contains:

| Column | Type | Purpose |
| --- | --- | --- |
| `id` | INTEGER PRIMARY KEY AUTOINCREMENT | Unique note identifier |
| `title` | TEXT NOT NULL | Note title |
| `subject` | TEXT NOT NULL | Subject or class name |
| `description` | TEXT NOT NULL | Note content |
| `created_at` | TEXT NOT NULL | Creation timestamp used to show when a note was added |

## Agile sprint plan

1. **Sprint 1 — Planning and UI design:** confirm the two-page scope, fields, and responsive visual style.
2. **Sprint 2 — Frontend:** build the Add Notes and View Notes templates, shared styling, and small interactions.
3. **Sprint 3 — Backend and database:** implement Flask routes, SQLite table creation, and create/read/delete operations.
4. **Sprint 4 — Integration and testing:** validate empty-field handling, persistence, deletion, navigation, and responsive layout; fix defects before release.

For a class team, assign names and actual work in the contribution table before publication. Do not claim work that a contributor did not do.

| Team member | Contribution |
| --- | --- |
| Add name | Add actual contribution |
| Add name | Add actual contribution |

## Screenshots

The screenshots below are included in the repository under `screenshots/`.

### Add Notes

![Student Notes Manager Add Notes page](screenshots/add-note.png)

### View Notes

![Student Notes Manager View Notes page](screenshots/view-notes.png)

## Publish to GitHub

1. Create a **public** repository named `student-notes-manager`.
2. Add the description: *A simple Student Notes Manager web application built using HTML, CSS, JavaScript, Python Flask and SQLite. It allows students to add, view and delete their study notes.*
3. From this project folder, run:
   ```bash
   git init
   git add app.py templates/ static/ screenshots/ README.md requirements.txt .gitignore
   git commit -m "Build Student Notes Manager"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/student-notes-manager.git
   git push -u origin main
   ```
4. Replace `YOUR-USERNAME` with the GitHub account that owns the repository. Add screenshots and fill in the team contribution table before calling the repository complete.

## Notes for maintainers

- The development server is intended for local learning and testing, not production hosting.
- For deployment, set a private `FLASK_SECRET_KEY` environment variable and turn off debug mode. Never commit real secrets.
- SQLite is suitable for this beginner project. If the app later needs multiple users or a hosted multi-instance deployment, plan a database and authentication upgrade.
