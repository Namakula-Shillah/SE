# Project Folder Structure Guide

## Overview
This document explains the folder structure and purpose of each directory in the Local Market and SME Sales & Inventory Management System.

## Main Directory Structure

```
local_market_and_sme_sales_and_inventory_management_system/
│
├── app/
│   ├── __init__.py                 # Application factory and initialization
│   ├── routes/                     # URL routes and page navigation
│   │   ├── __init__.py
│   │   ├── main.py                 # Main application routes
│   │   ├── auth_routes.py          # Authentication (login/logout)
│   │   ├── admin_routes.py         # Admin/Owner dashboard routes
│   │   ├── cashier_routes.py       # Cashier dashboard routes
│   │   ├── supplier_routes.py      # Supplier dashboard routes
│   │   └── tax_routes.py           # Tax authority dashboard routes
│   │
│   ├── models/                     # Database models and table definitions
│   │   └── __init__.py             # Product, Sale, Supply models
│   │
│   ├── templates/                  # HTML templates for user interface
│   │   ├── base.html               # Base template (navbar, footer)
│   │   ├── login.html              # Login page with role buttons
│   │   ├── dashboard_owner.html    # Owner/Admin dashboard
│   │   ├── dashboard_cashier.html  # Cashier dashboard
│   │   ├── dashboard_supplier.html # Supplier dashboard
│   │   └── dashboard_tax.html      # Tax authority dashboard
│   │
│   ├── static/                     # CSS, JavaScript, and images
│   │   └── style.css               # Global stylesheet
│   │
│   ├── forms/                      # Flask-WTF form definitions (future)
│   │   └── __init__.py
│   │
│   ├── services/                   # Business logic layer (future)
│   │   └── __init__.py             # Service classes for receipts, reports, etc.
│   │
│   ├── utils/                      # Helper and utility functions (future)
│   │   └── __init__.py             # Utility functions, decorators
│   │
│   └── config/                     # Application configuration settings
│       └── __init__.py             # Config class for different environments
│
├── database/                       # Database initialization package
│   └── __init__.py                 # SQLAlchemy instance
│
├── migrations/                     # Database migration scripts (future)
│   └── README.md                   # Migration instructions
│
├── tests/                          # Unit and integration tests
│   └── test_app.py                 # Sample test file
│
├── docs/                           # Project documentation and UML diagrams
│   └── README.md                   # Documentation index
│
├── instance/                       # Instance-specific files (databases, logs)
│
├── run.py                          # Application entrypoint
│
├── requirements.txt                # Python dependencies
│
├── .env                            # Environment variables (local)
│
├── README.md                       # Project overview and setup instructions
│
└── .gitignore                      # Git ignore patterns
```

## Folder Purpose Explanations

### 1. **app/** - Main Application Package
Contains all application source code organized by functionality. This is the core package.

### 2. **app/routes/** - URL Routes and Navigation
Handles all Flask routes (endpoints) and page navigation. Routes are organized by feature:
- `auth_routes.py` - Login/logout
- `admin_routes.py` - Owner dashboard
- `cashier_routes.py` - Cashier operations
- `supplier_routes.py` - Supplier operations
- `tax_routes.py` - Tax/reporting

### 3. **app/models/** - Database Models
Defines SQLAlchemy ORM models that map to database tables:
- `Product` - Inventory items
- `Sale` - Transaction records
- `Supply` - Supplier deliveries

### 4. **app/templates/** - HTML Templates
Jinja2 HTML templates for rendering user interfaces:
- `login.html` - Login page with role selection
- `base.html` - Base layout (navbar, footer, blocks)
- Dashboard templates for each user role

### 5. **app/static/** - Frontend Assets
Static files served directly by the web server:
- `style.css` - Global styles and responsive layout
- Future: JavaScript, images, fonts

### 6. **app/forms/** - Form Definitions
Flask-WTF forms for validation and CSRF protection (future).

### 7. **app/services/** - Business Logic Layer
Implements business logic separate from routes:
- Receipt generation
- Report calculations
- Data validation
- Complex operations

### 8. **app/utils/** - Utility Functions
Helper functions and decorators:
- Date formatting
- Pagination
- Error handling
- Custom decorators

### 9. **app/config/** - Configuration Settings
Environment-specific configuration:
- Database URI
- Secret keys
- Debug settings
- Feature flags

### 10. **database/** - Database Management
Database initialization and connection:
- SQLAlchemy instance
- Connection pooling (future)

### 11. **tests/** - Test Suite
Unit and integration tests:
- Route tests
- Model tests
- Service tests
- Integration tests

### 12. **docs/** - Documentation
Project documentation:
- Architecture diagrams
- API documentation
- User guides
- Database schema

## Current Routes Structure

The application uses modular route blueprints:

```python
# Each blueprint is registered in app/__init__.py
app.register_blueprint(main_bp)      # Main routes
app.register_blueprint(auth_bp)      # Auth routes (future)
app.register_blueprint(admin_bp)     # Admin routes (future)
app.register_blueprint(cashier_bp)   # Cashier routes (future)
app.register_blueprint(supplier_bp)  # Supplier routes (future)
app.register_blueprint(tax_bp)       # Tax routes (future)
```

## How to Add New Features

### Adding a New Route
1. Create a new file in `app/routes/` (e.g., `report_routes.py`)
2. Define the blueprint and routes
3. Register in `app/__init__.py`

### Adding a New Model
1. Create class in `app/models/__init__.py`
2. Use SQLAlchemy to define columns
3. Run database migrations

### Adding a New Service
1. Create module in `app/services/`
2. Implement business logic
3. Import and use in routes

### Adding Styling
1. Add CSS to `app/static/style.css`
2. Reference in templates using `url_for('static', filename='style.css')`

## Environment Setup

1. **Install dependencies**: `pip install -r requirements.txt`
2. **Set environment variables**: Create `.env` file with `SECRET_KEY` and `DATABASE_URI`
3. **Run the app**: `python run.py`
4. **Access**: http://127.0.0.1:5000

## Technology Stack

- **Framework**: Flask 3.0+
- **ORM**: SQLAlchemy 3.0+
- **Database**: SQLite (development)
- **Frontend**: HTML5, CSS3, Chart.js
- **Authentication**: Flask sessions
- **Templating**: Jinja2

## Notes

- All routes are protected by `login_required` decorator
- Database models are auto-created on app startup
- Blueprints allow modular, scalable architecture
- Configuration is centralized in `app/config/`
