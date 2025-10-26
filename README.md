# Vet Center API

<img alt="Vet Center API" height="70%" src="https://i.imgur.com/pvJqDgc.png">



This is the backend API for VetCenter, a platform for managing appointments, animals, and medical records for a veterinary clinic.

It is built with **FastAPI** and **SQLAlchemy**, designed for deployment on **Google Cloud Run** with a **Cloud SQL** (PostgreSQL) database.

---

## ✨ Key Features

* **JWT Authentication:** Secure login endpoints for both Tutors (clients) and Veterinarians (staff).
* **Animal Management:** Tutors can manage profiles for their pets.
* **Appointment Scheduling:** Tutors can create appointments for their animals.
* **Medical Records:** Veterinarians can create and manage medical records (`prontuários`), including exams and vaccine history, linked to appointments.
* **Notifications:** Automatic creation of appointment reminders.
* **Email Service:** Sends welcome emails to new tutors (via `fastapi-mail`).

---

## 🚀 Tech Stack

* **Framework:** [FastAPI](https://fastapi.tiangolo.com/)
* **Database:** [PostgreSQL](https://www.postgresql.org/)
* **ORM:** [SQLAlchemy](https://www.sqlalchemy.org/)
* **Authentication:** [PyJWT](https://pyjwt.readthedocs.io/en/stable/) for tokens, [Passlib](https://passlib.readthedocs.io/en/stable/) for password hashing
* **Async Server:** [Uvicorn](https://www.uvicorn.org/)
* **Deployment:** [Google Cloud Run](https://cloud.google.com/run)
* **Database Connector:** [Cloud SQL Python Connector](https://github.com/GoogleCloudPlatform/cloud-sql-python-connector)
* **Schema Validation:** [Pydantic](https://docs.pydantic.dev/latest/)

---

## 🖥️ Local Setup

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd vetbackend2
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    .\venv\Scripts\activate  # On Windows
    # source venv/bin/activate    # On macOS/Linux
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Create your `.env` file:**
    Create a file named `.env` in the root `vetbackend2` directory. Add your local database URL and other secrets.
    ```env
    # Example for local PostgreSQL database
    DATABASE_URL=postgresql://postgres:mysecretpassword@localhost:5432/vetdb
    
    # Secrets for JWT
    SECRET_KEY=YOUR_SUPER_SECRET_KEY_32_BYTES_HEX
    ALGORITHM=HS256
    ACCESS_TOKEN_EXPIRE_MINUTES=30

    # Optional: for sending welcome emails
    MAIL_USERNAME=your-email@gmail.com
    MAIL_PASSWORD=your-gmail-app-password
    MAIL_FROM=your-email@gmail.com
    MAIL_SERVER=smtp.gmail.com
    MAIL_PORT=587
    ```

5.  **Run the application:**
    ```bash
    python main.py
    ```

---

## 📚 API Documentation

Once the server is running, you can access the interactive API documentation (powered by Swagger UI) at:

[**http://127.0.0.1:8080/docs**](http://127.0.0.1:8080/docs)