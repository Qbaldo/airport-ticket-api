# Airport Ticket API

REST API for an airport ticket booking system, built with Django and Django REST Framework.

## Tech Stack

- Python 3.14
- Django 6.1
- Django REST Framework

## Features

- Managing airports
- Managing airplanes and their types
- Managing flight routes and crew
- Creating and managing flights
- Managing orders and selling tickets

## Project Status

Version: 0.99
Status: In development

## Installation

Clone the repository:

```powershell
git clone <repository-url>
cd airport-ticket-api 
```

Create and activate a virtual environment:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install dependencies:

```powershell
python -m pip install -r requirements.txt
```
### Database migrations:

```powershell

python manage.py migrate
```

### Running server:

```powershell
python manage.py runserver
```

### Running tests:

```powershell
python manage.py test
```

## License

This project is licensed under the GNU General Public License v3.0.