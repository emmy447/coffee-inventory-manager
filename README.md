# Coffee Inventory Manager

A lightweight inventory management system built with Flask and SQLite, designed to simulate real-world café stock tracking.

This project was inspired by my experience working in third-wave coffee environments, where inventory accuracy and low-stock awareness are critical to daily operations.

---

## Features

- Full CRUD functionality (Create, Read, Update, Delete)
- SQLite database with SQLAlchemy ORM
- Server-side form validation (non-negative quantities, required fields)
- Flash messaging system for user feedback
- Post/Redirect/Get (PRG) pattern implementation
- Low-stock filtering
- Category filtering
- Dynamic dropdown rendering with Jinja
- Template inheritance using `base.html`
- Confirmation before deletion
- Clean responsive UI with custom CSS

---

## Key Concepts Demonstrated

This project focuses on backend fundamentals and clean architecture:

- RESTful route design (GET vs POST handling)
- Query parameter filtering (`?low_stock=1`, `?category=Milk`)
- Dynamic SQL query building using SQLAlchemy
- Template inheritance and reusable layouts with Jinja
- Flash messages using Flask sessions
- Form validation patterns
- Separation of concerns (business logic vs presentation)
- Proper project structuring for GitHub

---

## Tech Stack

- Python
- Flask
- SQLite
- Flask-SQLAlchemy
- Jinja2
- HTML5
- Custom CSS

---

## Screenshots

Include the following screenshots in this repository:

1. **Inventory Dashboard**
![Inventory](screenshots/inventory.png)

2. **Add Ingredient Form**
![Add Form](screenshots/add-form.png)

3. **Low Stock Filter Applied**
![Low Stock](screenshots/low-stock-filter.png)

4. **Edit Ingredient Page**
![Edit Page](screenshots/edit-page.png)

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/coffee-inventory-manager.git
cd coffee-inventory-manager
```

Create and activate virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open in browser:

```
http://127.0.0.1:5000
```

---

## Future Improvements

- User authentication system
- Admin dashboard
- Sales tracking with automatic stock deduction
- Analytics dashboard (inventory usage trends)
- Cloud deployment (Render / Railway / Fly.io)

---

## Author

Built as a backend-focused portfolio project to strengthen Flask, database design, and web architecture fundamentals.