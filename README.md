# Local Market and SME Sales and Inventory Management System

A Flask-based inventory, sales, supplier, and tax tracking application for local markets and SMEs.

## Project Structure

- `app/` - Application package
  - `config/` - App configuration
  - `models/` - SQLAlchemy models
  - `routes/` - Flask routes and blueprints
  - `templates/` - Jinja2 templates
  - `static/` - CSS and frontend assets
  - `forms/` - Flask-WTF form definitions (future)
  - `services/` - Business logic and service layer (future)
  - `utils/` - Helper utilities (future)
- `database/` - Database initialization package
- `migrations/` - Database migration scripts
- `tests/` - Unit and integration tests
- `docs/` - Project documentation
- `.env` - Local environment variables
- `run.py` - Application entrypoint

## Run Locally

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Start the app:

```bash
python run.py
```

3. Open `http://127.0.0.1:5000`
