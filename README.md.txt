# 📝 Fullstack Todo App (React + Django REST)

A fullstack Todo application built using **React (Frontend)** and **Django REST Framework (Backend)**.  
Users can create, view, delete, and manage todo items through a clean UI connected to a REST API.

---

## 🚀 Features

- Add new todos
- View all todos
- Delete todos
- REST API using Django
- React frontend with API integration
- CORS enabled for frontend-backend communication

---

## 🛠️ Tech Stack

### Frontend
- React
- JavaScript
- HTML, CSS
- Axios / Fetch API

### Backend
- Django
- Django REST Framework
- SQLite3
- django-cors-headers

---

## 📂 Project Structure

fullstack-todo-app/
│
├── backend/
│ ├── backend/
│ ├── todoapp/
│ ├── manage.py
│ └── db.sqlite3
│
├── frontend/
│ ├── src/
│ ├── public/
│ └── package.json
│
├── .gitignore
└── README.md


---

## ⚙️ Backend Setup (Django)

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver


Backend will run at:

http://127.0.0.1:8000/


API Endpoint:

http://127.0.0.1:8000/api/todos/

⚙️ Frontend Setup (React)
cd frontend
npm install
npm start


Frontend will run at:

http://localhost:3000/

🔗 API Example

POST /api/todos/

{
  "title": "Test Todo",
  "description": "From backend",
  "completed": false
}

📌 Future Enhancements

User authentication (Login / Signup)

Edit todo functionality

JWT authentication

Deployment (Vercel + Render)

## Contributors
- Geeta Mittana (Owner)
- NSaiDeepak02 (Collaborator)

GitHub: https://github.com/GeetaMittana
