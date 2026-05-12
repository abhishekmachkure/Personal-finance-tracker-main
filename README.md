# 💰 Money Management System

A full-stack Money Management Web Application built using **Django** and **MySQL** that allows users to manage income and expenses with interactive dashboard visualizations.

---

## 🚀 Features

- 🔐 User Authentication (Login / Logout)
- ➕ Add Income
- ➕ Add Expense
- ❌ Delete Income / Expense
- 🔎 Filter Expenses by Category
- 📊 Dashboard Summary
  - Total Income
  - Total Expenses
  - Current Balance
- 📈 Bar Chart (Income vs Expense)
- 🥧 Pie Chart (Expenses by Category)
- 🗄 MySQL Database Integration
- 🎨 Responsive UI using Bootstrap

---

## ## 🖼️ ScreenShot

<p align="center">
  <img src="DashBoard.png" width="600">
</p>


---

## 🏗 Tech Stack

- **Backend:** Django (Python)
- **Database:** MySQL
- **Frontend:** HTML, Bootstrap
- **Visualization:** Chart.js
- **Server:** Gunicorn (Production)
- **Version Control:** Git & GitHub

---

## 📂 Project Structure
- money_management/
- │
- ├── dashboard/
- ├── expenses/
- ├── static/
- │ └── js/dashboard.js
- ├ ── templates/
- ├── manage.py
- ├── requirements.txt
- └── money_management/
- └── settings.py

---

## ⚙️ Installation (Local Setup)

### 1️⃣ Clone the repository

- git clone https://github.com/your-username/money-management.git
- cd money-management

## 2️⃣ Create virtual environment

python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows

## 3️⃣ Install dependencies

- pip install -r requirements.txt

## 4️⃣ Configure MySQL Database

- Update settings.py:

- DATABASES = {
  -  'default': {
   -     'ENGINE': 'django.db.backends.mysql',
    -    'NAME': 'money_management_db',
     -   'USER': 'your_user',
      -  'PASSWORD': 'your_password',
       - 'HOST': 'localhost',
        - 'PORT': '3306',
    - }
- }

5️⃣ Run Migrations

- python manage.py migrate

6️⃣ Run Server

- python manage.py runserver