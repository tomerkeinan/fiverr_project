# Fiverr Shareable Links Service

A backend service that allows sellers to generate short, trackable links for their Fiverr gigs. It handles link generation, redirection, click tracking, and analytics.

## Setup

### Prerequisites
*   Python 3.9+
*   PostgreSQL

### Installation

1.  **Clone the repository**:
    ```sh
    git clone https://github.com/tomerkeinan/fiverr_project.git
     cd fiverr_project
    ```

2.  **Create a virtual environment**:
    ```sh
    python -m venv .venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    ```

3.  **Install dependencies**:
    ```sh
    pip install -r requirements.txt
    ```

4.  **Database Setup**:
    *   Ensure PostgreSQL is running.
    *   Create a database named `fiverapp`.
    *   Update `database.py` with your credentials if they differ from the default (`myuser:testtest1`).

### Running the Application

Start the server using Uvicorn:

```sh
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.
Interactive API docs are at `http://127.0.0.1:8000/docs`.

## Architecture

The project follows a clean, modular structure using **FastAPI** and **SQLAlchemy**.

*   **`main.py`**: Entry point. Initializes the app and includes routers.
*   **`database.py`**: Handles database connection and session management.
*   **`models.py`**: SQLAlchemy ORM models defining the database schema (`Link`, `Click`).
*   **`schemas.py`**: Pydantic models for request/response validation.
*   **`routes/links.py`**: Contains all API endpoints (`POST /links`, `GET /{short_code}`, `GET /stats`).
*   **`utils.py`**: Helper functions for logic like short code generation and fraud validation.

### Key Interactions
1.  **Link Generation**: Checks for existing links for the seller. If none, generates a unique 6-char code and saves it.
2.  **Redirection**: Looks up the short code. If found, logs a click (after fraud check) and redirects the user.
3.  **Analytics**: Aggregates click data using efficient SQL queries to provide stats grouped by month.

## Testing

The project uses `pytest` for automated testing.

To run the tests:
```sh
pytest
```

This runs the test suite located in `tests/test_main.py`, covering:
*   Link creation
*   Idempotency (duplicate requests return same link)
*   Redirection
*   Analytics calculation

## AI Environment Setup

*   **IDE**: Android Studio / IntelliJ IDEA with Python plugin.
*   **AI Assistant**: Used Gemini Code Assist plugin for code generation, refactoring, and test writing. 
*   **Rules**: "Act as an expert developer", "Prefer modern practices", "Be concise".
