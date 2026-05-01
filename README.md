# Railway Flask Deploy

This project is a Flask application designed for deployment on [Railway](https://railway.app/).

## Features
- **hello.py**: A standalone script that returns "Hello".
- **main.py**: A Flask backend that handles requests.
- **Premium UI**: A sleek, modern frontend built with HTML/CSS and AJAX.
- **Railway Ready**: Includes `Procfile` (Gunicorn) and `requirements.txt`.

## Local Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the app:
   ```bash
   python main.py
   ```

## Railway Deployment
1. Push this repository to GitHub.
2. Connect your GitHub repo to Railway.
3. Railway will automatically detect the `Procfile` and deploy the Flask app using Gunicorn.
Test Railway deploy
