# E-Commerce Site

A Django-based e-commerce storefront with product browsing and search, category filtering, account registration, a session-based shopping cart, and Django admin management.

## Key Features

- Browse and search available products
- Filter products by category and view product details
- Register customer accounts
- Add, update, and remove products in a session-based cart
- Manage categories, products, accounts, and carts through Django admin

## Prerequisites

- Python 3
- `pip`

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_store
```

To replace existing categories and products with the bundled sample data:

```bash
python manage.py seed_store --reset
```

## Environment Variables

No `.env.example` file or environment-variable configuration is present in the repository. Django settings are currently defined directly in `greatcart/settings.py`, including the SQLite database path and Django secret key.

## Running the Project

```bash
python manage.py runserver
```

## Build

There is no separate application build script. Django static assets can be collected with:

```bash
python manage.py collectstatic --noinput
```

## Lint

No lint command or lint configuration is present in the repository.

## Tests

Run the Django test suite with:

```bash
python manage.py test
```

## Project Structure

- `greatcart/` - Django project settings, URL configuration, views, static assets, and WSGI/ASGI entry points
- `accounts/` - custom user model, registration form, and account views
- `category/` - category model and template context processor
- `store/` - product and category browsing, search, product details, and sample data command
- `carts/` - session cart and cart item models and views
- `templates/` - Django HTML templates
- `static/` - collected/static CSS, JavaScript, fonts, and images
- `manage.py` - Django management command entry point
