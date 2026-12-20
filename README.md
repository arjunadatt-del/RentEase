RentEase – Online House Rental Management System

RentEase is a Django-based web application designed to simplify the house rental process by connecting property owners, brokers, and tenants through a centralized platform.

Features

- User registration and login
- Role-based dashboards for Admin, Owner, Broker, and User
- Property listing and management
- Property verification by brokers
- Property search and browsing
- Booking requests and management
- Messaging between users and property owners
- Notifications for important activities
- Property reviews and feedback
- Broker commission management
- Admin dashboard and reports
- CSV report export

## Application Screenshots

### Homepage
![RentEase Homepage](static/images/screenshots/homepage.png)

### Property Listings
![Property Listings](static/images/screenshots/property_list.png)

### Property Details
![Property Details](static/images/screenshots/property_detail.png)

### Login
![Login Page](static/images/screenshots/login.png)

### Registration
![Registration Page](static/images/screenshots/register.png)

### Owner Dashboard
![Owner Dashboard](static/images/screenshots/owner_dashboard.png)

### Admin Dashboard
![Admin Dashboard](static/images/screenshots/admin_dashboard.png)

### Reports
![Reports](static/images/screenshots/reports.png)

Technology Stack

- Backend: Python, Django
- Frontend: HTML, CSS, Bootstrap
- Database: SQLite
- Icons: Bootstrap Icons
- Version Control: Git and GitHub

Project Structure

RentEase/
├── accounts/
├── bookings/
├── properties/
├── reports/
├── config/
├── templates/
├── static/
├── media/
├── manage.py
└── requirements.txt

Installation and Setup

1. Clone the repository:

git clone https://github.com/arjunadatt-del/RentEase.git

2. Navigate to the project folder:

cd RentEase

3. Create a virtual environment:

python -m venv .venv

4. Activate the virtual environment (Windows):

.venv\Scripts\activate

5. Install dependencies:

pip install -r requirements.txt

6. Apply migrations:

python manage.py migrate

7. Start the development server:

python manage.py runserver

8. Open the application:

http://127.0.0.1:8000/

Project Purpose

This project was developed as a college project to demonstrate web application development using Django, database management, authentication, and role-based functionality.

Author

Developed as a Django learning and portfolio project.
