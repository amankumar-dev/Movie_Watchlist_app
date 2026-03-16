# 🎬 Movie Watchlist App

A CLI-based Movie Watchlist Management System built using **Python and PostgreSQL**.

This application allows users to register, login, and manage their personal movie watchlist with role-based access control.

---

## 🚀 Features

- 🔐 Secure Authentication System (Admin / User)
- 🔑 Password hashing using bcrypt
- 🎬 Add movies to watchlist
- 📋 View all saved movies
- ✏️ Update movie details
- ❌ Delete movies
- 🗄 PostgreSQL database integration
- 🌱 Environment variable management using `.env`
- 🧩 Clean modular architecture

---

## 🏗 Project Structure

```
Movie_Watchlist_app/
│
├── app.py               # Main CLI entry point
├── auth.py              # Authentication logic & password hashing
├── database.py          # Database connection & queries
├── requirements.txt     # Project dependencies
├── .env.example         # Sample environment variables
├── .gitignore
└── README.md
```

---

## 🛠 Tech Stack

- Python 3.x
- PostgreSQL
- psycopg2
- bcrypt
- python-dotenv

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/amankumar-dev/Movie_Watchlist_app.git
cd Movie_Watchlist_app
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv .venv
```

Activate:

Windows:
```bash
.venv\Scripts\activate
```

Mac/Linux:
```bash
source .venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Setup PostgreSQL Database

Create a database:

```sql
CREATE DATABASE movie_watchlist;
```

Create a `.env` file in root folder:

```
DB_NAME=movie_watchlist_db
DB_USER=your_username
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

---

### 5️⃣ Run the Application

```bash
python app.py
```

---

## 🔐 Authentication System

- Passwords are securely hashed using bcrypt.
- Role-based access:
  - **Admin** → Manage users & system
  - **User** → Manage personal watchlist

---

## 🎬 Core Functionalities

Users can:

- ➕ Add new movies
- 📋 View saved movies
- ✏️ Update movie details
- ❌ Remove movies
- 🔎 Track watch status

This simulates a real-world CRUD application using PostgreSQL.

---

## 🎯 Learning Outcomes

This project demonstrates:

- Database schema design
- Secure password hashing
- Role-based access control
- Environment variable management
- Modular Python project structure
- CRUD operations with PostgreSQL

---

## 🚀 Future Improvements

- Search & filter movies
- Movie rating system
- Genre categorization
- REST API version (FastAPI)
- Web frontend (React)
- Docker containerization
- Unit testing with pytest

---

## 👨‍💻 Author

Aman Kumar  
Portfolio: https://portfolioamankumar.vercel.app  

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!
