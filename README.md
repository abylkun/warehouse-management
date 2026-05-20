#  Warehouse Inventory Management System

A full-featured web application for warehouse inventory management built with Django.

##  Project Goal
Track products, categories, stock levels, and income/expense operations in real time.

## 🛠️ Technologies Used
- Python 3.14
- Django 6.0
- SQLite
- Bootstrap 5
- Chart.js
- HTML5, CSS3, JavaScript

##  Project Structure
django_project/
├── mysite/          # Project settings and main URLs
├── inventory/       # Products, categories, suppliers
├── transactions/    # Income and expense operations
├── accounts/        # User authentication and registration
├── manage.py        # Django management file
└── README.md        # Project documentation

## ⚙️ How to Run
1. Clone the project
2. Create virtual environment:
   python -m venv venv
3. Activate virtual environment:
   venv\Scripts\activate
4. Install dependencies:
   pip install django Pillow
5. Apply migrations:
   python manage.py migrate
6. Create superuser:
   python manage.py createsuperuser
7. Run server:
   python manage.py runserver
8. Open in browser: http://127.0.0.1:8000

##  User Roles
- **Administrator** — full access, manage all data
- **Storekeeper** — add and update products and operations

##  Main Features
- User registration and login with roles
- Add, edit, delete products
- Category management
- Stock quantity adjustment (income/expense)
- Low stock alerts
- Operations history
- Search and filter products
- Real-time charts and statistics

##  Author
Student project — Warehouse Inventory Management System
