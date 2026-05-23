# HabitFlow

Minimal Django habit tracker with Google OAuth via `django-allauth`.

## Setup

1. Create a Python virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Set any local environment variables you need, such as `SECRET_KEY` and `DEBUG`.

3. Run migrations:

```bash
python manage.py migrate
```

4. Create an admin user:

```bash
python manage.py createsuperuser
```

5. Run the development server:

```bash
python manage.py runserver
```

6. Open the Django admin:

```
http://localhost:8000/admin/
```

Log in with the superuser account from step 4.

7. Configure the Django Site entry from the admin panel:
   - Go to **Sites**.
   - Open the site matching `SITE_ID` in `habitflow/settings.py`.
   - For local development, this project currently uses `SITE_ID = 2`.
   - Set **Domain name** to `localhost:8000`.
   - Set **Display name** to `HabitFlow`.

8. Create the Google SocialApp from the admin panel:
   - Go to **Social applications**.
   - Click **Add social application**.
   - Provider: `Google`
   - Name: `HabitFlow`
   - Client id: your Google OAuth client ID
   - Secret key: your Google OAuth client secret
   - Key: leave blank
   - Sites: move `localhost:8000` into **Chosen sites**
   - Save.

## Google OAuth Setup

1. In Google Cloud Console, create OAuth credentials for a Web application.
2. Add Authorized JavaScript origin:

```
http://localhost:8000
```

3. Add Authorized redirect URI:

```
http://localhost:8000/accounts/google/login/callback/
```

4. Copy the client ID and client secret into the Django admin SocialApp created above.

## Notes

- Landing page at `/` shows Google login for unauthenticated users.
- Authenticated users are redirected to `/home/`.
- Habit tracker pages are protected and scoped to the logged-in Google user.
- Habit completion toggling uses POST forms and is scoped to the logged-in user.
