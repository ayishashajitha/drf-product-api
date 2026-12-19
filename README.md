# Product Management API

A learning project built with Django REST Framework. It includes CRUD endpoints, model permissions and groups, JWT and token authentication, product ownership, tags, pagination, local search, Algolia search, and a small JavaScript demo frontend.

## Setup

Use Python and create a virtual environment, then install the dependencies:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

The local API is at `http://127.0.0.1:8000/api/products/`, the browsable admin is at `/admin/`, and the demo storefront is at `/api/demo/`.

## Algolia search

Algolia search is optional. Set these environment variables in the same terminal before starting the server:

```powershell
$env:ALGOLIA_APP_ID = "your-application-id"
$env:ALGOLIA_SEARCH_KEY = "your-search-only-api-key"
$env:ALGOLIA_INDEX_NAME = "algolia_products"
```

Use a Search-Only API Key for search. Never put an Admin API Key in the frontend or commit any API key. The `algolia_products.json` file contains public sample records that can be uploaded to the Algolia index.

For local development, Django uses a development-only fallback secret key. Set `DJANGO_SECRET_KEY` from a secure environment variable for any deployment; do not use the fallback outside local learning.
