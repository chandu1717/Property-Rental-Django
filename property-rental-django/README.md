# Property Rental Django

A comprehensive property rental management system built with Django, featuring property listings, user management, and a responsive frontend.

## Features

- Property listings with detailed information
- User authentication and profiles
- Responsive web design
- Admin panel for property management
- Contact forms and services pages
- Image galleries for properties
- Search and filtering capabilities

## Tech Stack

- **Backend**: Django 4.2
- **Database**: MySQL
- **Frontend**: HTML5, CSS3, JavaScript
- **CSS Framework**: Bootstrap
- **Icons**: Flaticon, Icomoon
- **Animations**: AOS (Animate On Scroll)

## Installation

### Prerequisites

- Python 3.8+
- MySQL Server
- Git

### Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/property-rental-django.git
   cd property-rental-django
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install django
   ```

4. **Set up the database:**
   - Create a MySQL database named `rental_db`
   - Update database credentials in `rental_system/settings.py` if needed

5. **Run migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a superuser:**
   ```bash
   python manage.py createsuperuser
   ```

7. **Collect static files:**
   ```bash
   python manage.py collectstatic
   ```

8. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

Visit `http://127.0.0.1:8000/` to view the application.

## Usage

- **Admin Panel**: Access at `/admin/` with superuser credentials
- **Property Listings**: Browse available properties
- **User Registration**: Sign up for an account
- **Contact**: Use the contact form for inquiries

## Project Structure

```
property-rental-django/
├── rental_system/          # Main Django project
├── rentals/               # Main app
├── templates/             # HTML templates
├── staticfiles/           # Static assets (CSS, JS, images)
├── css/                   # Custom stylesheets
├── js/                    # JavaScript files
├── images/                # Image assets
└── scss/                  # SCSS source files
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project uses the [Creative Commons Attribution 3.0 License](https://creativecommons.org/licenses/by/3.0/) for the template design.

Template by [Untree.co](https://untree.co/)

## Acknowledgments

- Template design by Untree.co
- Icons from Flaticon and Icomoon
- Bootstrap framework
- Django framework
