# Asset Management System

## Prerequisites
- Python 3.8+
- MySQL Server

## Installation

1.  **Clone/Navigate to the directory**:
    ```bash
    cd /home/siddu/Music/Asset-Management-System
    ```

2.  **Create a Virtual Environment** (Recommended):
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Database Setup**:
    - Update `config.py` with your MySQL credentials.
    - Run the seeding script: `python seed_db.py`

5.  **Run the App**:
    ```bash
    python app.py
    ```

## Credentials
- **Admin**: `admin` / `admin123`
- **User**: `user` / `user123`
