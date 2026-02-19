
from flask import Flask, Blueprint, g, session, url_for
from functools import wraps
import sys

# Mock config
MEMBERSHIP_TIERS = {
    "free": {"ddos_protection": False},
    "elite_pro": {"ddos_protection": True}
}

# Mock decorator from ddos_protection.py (simplified for reproduction)
def ddos_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not g.get("user"):
            return "Redirect to login"
            
        user_dict = dict(g.user)
        user_tier = user_dict.get("membership_tier", "free")
        
        tier_data = MEMBERSHIP_TIERS.get(user_tier, MEMBERSHIP_TIERS["free"])
        if not tier_data.get("ddos_protection", False):
            print("Attempting redirect to index...")
            try:
                # This is the problematic line
                return url_for("index")
            except Exception as e:
                print(f"Caught expected error: {e}")
                raise e
            
        return f(*args, **kwargs)
    return decorated_function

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

@app.route('/test-ddos')
@ddos_required
def test_ddos():
    return "DDoS Protected Content"

# Reproduction
with app.test_request_context():
    # Simulate logged in free user
    g.user = {"membership_tier": "free", "id": 1}
    
    print("Testing ddos_required with free user...")
    try:
        # Call the decorated function logic directly (conceptually)
        # But we can just call the route handler
        test_ddos()
    except Exception as e:
        print(f"\nReproduction successful! Error: {e}") 
