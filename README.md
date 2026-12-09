# Dribbble Clone - Django Experiment

A simple Dribbble-inspired landing page built with Django.

## Included experiment requirements
- Django project and `gallery` app
- Navigation links: Inspiration, Find Work, Learn Design, Go Pro, Sign In, Sign Up
- Headline and search bar
- Responsive design-shot cards
- Designer names and likes below each image
- Explore call-to-action
- Footer with editable student name and register number placeholders

## Run locally
1. Install Python 3.10+.
2. Open a terminal in this folder.
3. Create and activate a virtual environment (optional but recommended).
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Apply migrations and start the server:

   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

6. Open http://127.0.0.1:8000/

## Django admin
Create an admin user with:

```bash
python manage.py createsuperuser
```

Then visit http://127.0.0.1:8000/admin/

## Customize
Edit the student name and register number in `gallery/templates/gallery/home.html`.
The sample design cards use remote placeholder images; replace their image URLs with your own images if needed.
