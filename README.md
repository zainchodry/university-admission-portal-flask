# 🎓 University Admission Portal (Flask Project)

A complete University Admission Portal built using **Flask**, **SQLite**, and **Bootstrap**.  
It allows students to **register**, **log in**, **apply for admission**, and lets admins **review applications**.

---

## 🧩 Features

### 👨‍🎓 For Students
- Register and log in securely  
- Submit admission applications  
- View submitted applications and their status  
- Simple and clean dashboard  

### 🧑‍💼 For Admins
- Admin login  
- View all student applications  
- View application details  
- Approve or reject applications  

---

## ⚙️ Tech Stack

| Component | Technology Used |
|------------|-----------------|
| Backend | Flask (Python) |
| Frontend | HTML5, CSS3, Bootstrap 5 |
| Database | SQLite |
| Forms | Flask-WTF |
| Authentication | Flask-Login |

---

## 🗂️ Project Structure

```
university_admission_portal/
│
├── run.py
├── config.py
├── requirements.txt
│
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── forms.py
│   ├── routes.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── register.html
│   │   ├── login.html
│   │   ├── dashboard.html
│   │   ├── apply.html
│   │   ├── admin_dashboard.html
│   │   └── view_application.html
│   └── static/
│       └── css/style.css
│
└── instance/
    └── config.py (optional)
```

---

## 🚀 Getting Started

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/zainchodry/university-admission-portal-flask.git
cd university-admission-portal-flask
```

### 2️⃣ Create a Virtual Environment
```bash
python -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate    # Windows
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Initialize the Database
```bash
python
>>> from app import create_app, db
>>> app = create_app()
>>> app.app_context().push()
>>> db.create_all()
>>> exit()
```

### 5️⃣ Run the Application
```bash
python run.py
```

### 6️⃣ Access the App
Open your browser at: http://127.0.0.1:5000

---

## 👨‍💻 Usage
- Register a new student account
- Login and submit an admission application
- Admins can login with `is_admin=True` to view all applications
- Dashboard shows submitted applications

---

## 🔑 Notes
- Passwords are stored in plain text for simplicity (for production, use hashing e.g., bcrypt)
- Admin user creation can be done manually in DB or extend registration form
- Styling uses Bootstrap 5; you can customize the CSS in `static/css/style.css`

---

## 📄 License
MIT License