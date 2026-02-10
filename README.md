
🗄️ Private Bin – Backend

Private Bin is a secure paste-sharing backend service built with FastAPI and MySQL.
It allows users to create and share text pastes with features like expiry time, one-time access, and password protection.

This project is designed as a REST API, with a separate frontend (Streamlit or any client) consuming the API.

🚀 Features

✅ Create private text pastes

⏳ Expiry-based pastes (auto-invalid after a time)

🔥 One-time read pastes

🔐 Password-protected pastes (bcrypt hashing)

🌐 RESTful API with proper HTTP status codes

🧠 Clean separation of backend and frontend

🐬 MySQL database with SQLAlchemy ORM

🏗️ Tech Stack

Backend Framework: FastAPI

Database: MySQL

ORM: SQLAlchemy

Security: Passlib (bcrypt)

API Docs: Swagger (OpenAPI)

📁 Project Structure
backend/
│
├── app/
│   ├── main.py        # FastAPI application
│   ├── models.py     # SQLAlchemy models
│   ├── schemas.py    # Pydantic schemas
│   └── db.py         # Database connection
│
├── create_tables.py  # DB table creation script
├── requirements.txt
└── README.md

⚙️ Setup Instructions
1️⃣ Clone the repository
git clone https://github.com/your-username/private-bin-backend.git
cd private-bin-backend

2️⃣ Create and activate virtual environment
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Configure environment variables

Create a .env file in the root directory:

DATABASE_URL=mysql+pymysql://username:password@localhost:3306/private_bin


Make sure the database private_bin exists in MySQL.

5️⃣ Create database tables
python create_tables.py

6️⃣ Run the server
uvicorn app.main:app --reload


API will be available at:

http://localhost:8000


Swagger UI:

http://localhost:8000/docs

📡 API Endpoints
➕ Create Paste

POST /paste

{
  "content": "Hello world",
  "expires_in": 3600,
  "one_time": true,
  "password": "secret123"
}

📖 View Public Paste

GET /paste/{paste_id}

Returns paste content if:

not expired

not password-protected

not already accessed (one-time)

🔐 Access Protected Paste

POST /paste/{paste_id}/access

{
  "password": "secret123"
}

🔐 Security Design

Passwords are never stored in plain text

All passwords are hashed using bcrypt

Sensitive data is sent via POST request bodies

One-time pastes are invalidated after first successful read

🧠 Design Decisions

Backend stores all timestamps in UTC

Expiry logic is enforced at read time

API is stateless and frontend-agnostic

Separate endpoints for public and protected access
