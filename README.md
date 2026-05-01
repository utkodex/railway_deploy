# Railway Streamlit Deploy

This project is a simple Streamlit application designed for deployment on [Railway](https://railway.app/).

## Features
- **hello.py**: A standalone script that returns "Hello".
- **app.py**: A premium Streamlit interface that executes `hello.py` via a button click.
- **Railway Ready**: Includes `Procfile` and `requirements.txt`.

## Local Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the app:
   ```bash
   streamlit run app.py
   ```

## Railway Deployment
1. Push this repository to GitHub.
2. Connect your GitHub repo to Railway.
3. Railway will automatically detect the `Procfile` and deploy the app.
Test Railway deploy
