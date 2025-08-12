# Flask Outboard App

A scalable Flask backend for electric outboard testing with ESP8266 integration and React frontend.

## Setup

1. Create and activate a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```
2. Install requirements:
   ```
   pip install -r requirements.txt
   ```
3. Set up your database and environment variables.
4. Run the app in development:
   ```
   python run.py
   ```

## Production Deployment Options

### 1. Gunicorn (Linux/macOS)

Install Gunicorn:

```
pip install gunicorn
```

Run the app:

```
gunicorn -w 4 -b 0.0.0.0:8000 run:app
```

### 2. Waitress (Windows)

Install Waitress:

```
pip install waitress
```

Run the app:

```
waitress-serve --port=8000 run:app
```

### 3. Other Options

- Use **uWSGI** or **mod_wsgi** for advanced deployments
- Deploy to **Render**, **Railway**, **Fly.io**, **Heroku**, or **Docker**
- Use **Nginx** as a reverse proxy for SSL and static files

## Notes

- Never use Flask's built-in server in production
- Set `debug=False` in production
- Configure environment variables securely
