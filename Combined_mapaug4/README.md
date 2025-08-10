# Combined_mapaug4

Django project with 4 apps:
- **cisc**: login/register and base navigation
- **repository**: event repository + map editor (Leaflet)
- **event_form**: simple "create event" page that redirects to map
- **app4**: placeholder

## Quickstart

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Go to http://127.0.0.1:8000/login/ to sign in or register, then you'll land on the repository.
