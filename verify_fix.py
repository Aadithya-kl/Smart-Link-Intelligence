
from flask import Flask, Blueprint, url_for

# Setup Flask app
app = Flask(__name__)
app.secret_key = "secret"

# Create blueprints
main_bp = Blueprint('main', __name__)
@main_bp.route('/')
def index():
    return "Index Page"

auth_bp = Blueprint('auth', __name__)
@auth_bp.route('/login')
def login():
    return "Login Page"

app.register_blueprint(main_bp)
app.register_blueprint(auth_bp)

# Verification
with app.test_request_context():
    print("Testing url_for('main.index')...")
    try:
        url = url_for("main.index")
        print(f"Success! URL: {url}")
    except Exception as e:
        print(f"Error: {e}")

    print("Testing url_for('auth.login')...")
    try:
        url = url_for("auth.login")
        print(f"Success! URL: {url}")
    except Exception as e:
        print(f"Error: {e}")
