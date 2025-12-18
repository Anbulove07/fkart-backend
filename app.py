from flask import Flask, request
from flask_cors import CORS

from routes.auth_routes import auth_bp
from routes.admin_routes import admin_bp
from routes.user_routes import user_bp
from routes.api_routes import api_bp

app = Flask(__name__)
CORS(app)

# =========================
# REGISTER BLUEPRINTS
# =========================
app.register_blueprint(auth_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(user_bp)
app.register_blueprint(api_bp)

# =========================
# ROOT HEALTH CHECK
# =========================
@app.route("/")
def home():
    return "Food Management System API Running"

# =========================
# IMPORTANT:
# DO NOT USE context_processor FOR AUTH
# Auth is handled in JS + /me API
# =========================

if __name__ == "__main__":
    # app.run(debug=True, port=5001, use_reloader=False)
    app.run()
