# Flask Website

This is a Flask web application project designed to demonstrate the capabilities of the Flask framework. Below are the details regarding the project structure, setup instructions, and usage.

## Project Structure

```
flask-website
├── app
│   ├── __init__.py
│   ├── routes.py
│   ├── models.py
│   ├── forms.py
│   ├── extensions.py
│   ├── templates
│   │   ├── base.html
│   │   ├── index.html
│   │   └── 404.html
│   └── static
│       ├── css
│       │   └── main.css
│       ├── js
│       │   └── main.js
│       └── svg
├── tests
│   ├── conftest.py
│   └── test_basic.py
├── instance
│   └── config.py
├── migrations
├── config.py
├── requirements.txt
├── .flaskenv
├── .gitignore
├── run.py
├── wsgi.py
└── README.md
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd flask-website
   ```

2. **Create a virtual environment:**
   ```
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - On Windows:
     ```
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```
     source venv/bin/activate
     ```

4. **Install the required packages:**
   ```
   pip install -r requirements.txt
   ```

5. **Set up the environment variables:**
   Create a `.flaskenv` file in the root directory with the following content:
   ```
   FLASK_APP=run.py
   FLASK_ENV=development
   ```

6. **Run the application:**
   ```
   flask run
   ```

## Usage

- Navigate to `http://127.0.0.1:5000` in your web browser to access the application.
- The main landing page is served from `app/templates/index.html`.
- If you encounter a 404 error, the custom error page is defined in `app/templates/404.html`.

## Testing

To run the tests, use the following command:
```
pytest
```

## License

This project is licensed under the MIT License.