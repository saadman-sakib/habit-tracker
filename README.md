# HabitFlow

Minimal Django habit tracker with Google OAuth via `django-allauth`.

## Setup

1. Create a Python virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Create a `.env` file from `.env.example` and set your Google OAuth credentials.

3. Run migrations:

```bash
python manage.py migrate
```

4. Create a site entry or ensure the correct `SITE_ID` is configured in Django admin.
   - For local development, use the site entry for `localhost:8000` and set `SITE_ID = 2` in `habitflow/settings.py`.

5. Create a Google `SocialApp` in Django admin:
   - App name: HabitFlow
   - Provider: Google
   - Client id: from Google Cloud Console
   - Secret key: from Google Cloud Console
   - Sites: select the `localhost:8000` site entry

6. Run the development server:

```bash
python manage.py runserver
```

## Google OAuth Setup

1. In Google Cloud Console, create OAuth credentials for a Web application.
2. Add Authorized redirect URI:

```
http://localhost:8000/accounts/google/login/callback/
```

3. Copy `CLIENT_ID` and `CLIENT_SECRET` into `.env`.

## Notes

- Landing page at `/` shows Google login for unauthenticated users.
- Authenticated users are redirected to `/home/`.
- Habit tracker pages are protected and scoped to the logged-in Google user.
- Habit completion toggling uses JavaScript fetch requests.
