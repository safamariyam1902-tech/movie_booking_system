# 🎬 Movie Booking System

A web-based Movie Booking System developed using **Python and Django**. This application allows users to explore available movies, view movie details, select shows, choose seats, and book movie tickets online.

## 🚀 Features

- **User Registration:** Create a new account.
- **User Login:** Secure user authentication.
- **Movie Listings:** Browse available movies with posters and details.
- **Movie Details:** View information about selected movies.
- **Show Selection:** Choose available movie shows.
- **Seat Selection:** Select seats for your preferred show.
- **Ticket Booking:** Book movie tickets easily.
- **Booking Confirmation:** View booking confirmation details.
- **Manage Bookings:** View and manage your bookings.
- **Admin Management:** Manage movies, shows, and bookings through Django Admin.

## 🛠️ Technologies Used

- Python
- Django
- HTML5
- CSS3
- SQLite3
- JavaScript

## 📂 Project Structure

```text
movie_booking_system/
│
├── assets/
├── bookings/
│   ├── migrations/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── media/
│   └── movie_posters/
│
├── movie_booking_system/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── static/
│   └── style.css
│
├── templates/
│   ├── home.html
│   ├── login.html
│   ├── register.html
│   ├── movie_list.html
│   ├── movie_detail.html
│   ├── show_selection.html
│   ├── seat_selection.html
│   ├── booking_confirmation.html
│   └── manage_bookings.html
│
├── manage.py
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/safamariyam1902-tech/movie_booking_system.git
```

### 2. Navigate to the Project Folder

```bash
cd movie_booking_system
```

### 3. Create a Virtual Environment

```bash
python -m venv .env
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.env\Scripts\Activate
```

### 5. Install Django

```bash
pip install django
```

If a `requirements.txt` file is available, install all dependencies using:

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create a Superuser

```bash
python manage.py createsuperuser
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

### 9. Open in Browser

Visit:

```text
http://127.0.0.1:8000/
```

## 🔐 Admin Panel

Access the Django administration panel:

```text
http://127.0.0.1:8000/admin/
```

Log in using the superuser credentials created during setup.

## 🎯 Project Objective

The main objective of this project is to develop a simple and user-friendly online movie ticket booking platform. It demonstrates practical implementation of Django, database management, user authentication, CRUD operations, and dynamic web application development.

## 📌 Future Improvements

- Online payment integration.
- Email booking confirmation.
- QR code generation for tickets.
- Real-time seat availability.
- Improved responsive user interface.

## 👩‍💻 Author

**Safa Mariyam**

GitHub: [@safamariyam1902-tech](https://github.com/safamariyam1902-tech)

## ⭐ Support

If you like this project, don't forget to give it a ⭐ on GitHub!

---

**Thank you for visiting my Movie Booking System project!** 🎥
