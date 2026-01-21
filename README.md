# Multi-tenant URL Shortener

A rebrandable URL shortener built with Django. Supports multiple resellers/tenants on a single backend, serving different branding based on the domain name.

## Features
- **Multi-tenancy**: Identifies tenant via `Host` header.
- **Rebranding**: Custom logo, title, primary/secondary colors per tenant.
- **Shortening**: Simple URL shortener logic.
- **Redirects**: Fast redirection to original URLs.

## Project Structure
- `core`: Handles Tenant models and Middleware.
- `shortener`: Handles URL shortening logic and views.
- `templates`: Base HTML templates with dynamic theming.

## Setup Instructions

1.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Migrate Database**
    ```bash
    python manage.py migrate
    ```

3.  **Seed Test Data**
    (Optional) Create admin user and 2 test tenants (`localhost:8000` and `127.0.0.1:8000`)
    ```bash
    python manage.py shell < seed_tenants.py
    ```

4.  **Run Server**
    ```bash
    python manage.py runserver
    ```

## Testing/Verification

### 1. "Red Brand" (Localhost)
Visit `http://localhost:8000`
- You should see the "Red Reseller" branding.
- Create a short link. It will work under this domain.

### 2. "Blue Brand" (IP Address)
Visit `http://127.0.0.1:8000`
- You should see the "Blue Reseller" branding.
- The same backend is serving this request, but with different styling.

## Admin
Visit `/admin` to manage Tenants and Links.
- **User**: `admin`
- **Password**: `password`
