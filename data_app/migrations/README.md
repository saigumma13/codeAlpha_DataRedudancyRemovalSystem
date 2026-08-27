# CodeAlpha Data Redundancy Removal System

This is a web application developed using Django to identify duplicate data and prevent redundant data from being stored in the database.

## Features

- Detects duplicate data
- Validates user input
- Prevents duplicate entries
- Stores only unique data
- Displays verified data
- Uses SQLite database

## Technologies Used

- Python
- Django
- SQLite
- HTML

## How It Works

1. User enters data.
2. The system checks whether the data already exists.
3. If the data is unique, it is saved.
4. If the data is duplicate, it is rejected.
5. Only verified unique data is stored in the database.

## How to Run

1. Install requirements:

pip install -r requirements.txt

2. Run database migrations:

python manage.py migrate

3. Start the server:

python manage.py runserver

4. Open:

http://127.0.0.1:8000/

## Author

Sai Gumma