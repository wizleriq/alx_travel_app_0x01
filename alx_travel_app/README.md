 ALX Travel App
The ALX Travel App is a Django-based web application designed to manage hotel listings, guest information, and bookings efficiently. It provides a structured backend for handling travel-related data such as destinations, hotels, rooms, and booking records.
Overview
This project is part of the ALX Software Engineering Program, focusing on Django backend development.
It demonstrates model relationships, API endpoints, and CRUD operations using Django REST Framework (if enabled).

 Features
1. Add, view, update, and delete hotel listings
2. Manage guest bookings with the number of guests and stay duration
3. Organized admin panel for managing all data

RESTful API endpoints for frontend integration
SQLite (default) or PostgreSQL database support

 Tech Stack
1. Python 3.x
2. Django 5.x
3. Django REST Framework (DRF)
4. SQLite / PostgreSQL

Installation & Setup

Clone the repository

git clone https://github.com/<your-username>/alx_travel_app.git
cd alx_travel_app

Ensure Django and DRF are installed

pip install django djangorestframework drf-yasg

Apply migrations

python manage.py makemigrations
python manage.py migrate

Start the development server

python manage.py runserver

Access the app in your browser

http://127.0.0.1:8000/

 API Endpoints
 
Listings
Method	Endpoint	Description
GET	/api/listings/	Retrieve all listings
POST	/api/listings/	Create a new listing
GET	/api/listings/<id>/	Retrieve a specific listing
PUT	/api/listings/<id>/	Update an existing listing
DELETE	/api/listings/<id>/	Delete a listing

Bookings
Method	Endpoint	Description
GET	/api/bookings/	Retrieve all bookings
POST	/api/bookings/	Create a new booking
GET	/api/bookings/<id>/	Retrieve a specific booking
PUT	/api/bookings/<id>/	Update booking details
DELETE	/api/bookings/<id>/	Cancel a booking

 Learning Objectives
Understand Django ORM and migrations
Implement RESTful APIs using Django REST Framework
Manage model relationships (e.g., Bookings ↔ Listings ↔ Users)
Handle non-nullable fields and default values properly
Learn database migrations and rollback techniques
