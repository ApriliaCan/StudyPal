# StudyPal 📚
### Your Personal Study Companion

StudyPal is a simple web-based study companion designed to help students organize their tasks and track their study activities.

## Features

- **Task Management:** Add, view, complete, and delete study tasks.
- **Task Priorities:** Organize tasks using Low, Medium, and High priorities.
- **Deadlines:** Set deadlines for individual tasks.
- **Study Sessions:** Record Focus and Break sessions.
- **Study Statistics:** Track total focus sessions, total study time, today's study time, and completed tasks.
- **Data Persistence:** Store tasks and study sessions in JSON files.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- JSON

## Project Structure

```text
StudyPal/
├── app.py
├── requirements.txt
├── models/
├── services/
├── utils/
├── templates/
├── static/
└── data/
```

## Installation and Setup

1. Clone this repository:

   ```bash
   git clone https://github.com/ApriliaCan/StudyPal.git
   ```

2. Navigate to the project folder:

   ```bash
   cd StudyPal
   ```

3. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Activate the virtual environment.

   Windows PowerShell:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

5. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Run the application:

   ```bash
   python app.py
   ```

7. Open your browser and visit:

   ```text
   http://127.0.0.1:5000/
   ```

## Data Storage

StudyPal uses JSON files to store application data:

- `data/tasks.json` stores task records.
- `data/sessions.json` stores study session records.

## Project Purpose

This project was developed as a practical application of Python programming concepts, including variables, data types, conditional statements, loops, functions, object-oriented programming, exception handling, file handling, and modular programming.

---

**Made with 💜 by StudyPal**
