import os
from flask import Flask

def create_app():
    base_dir = os.path.abspath(os.path.dirname(__file__))

    app = Flask(
        __name__,
        template_folder=os.path.join(base_dir, '..', 'templates'),
        static_folder=os.path.join(base_dir, '..', 'static')
    )

    # Secret key from environment
    app.config['SECRET_KEY'] = os.environ.get(
        "SECRET_KEY", "fallback-dev-key"
    )

    # ✅ SECURITY HEADERS — INSIDE create_app
    @app.after_request
    def set_security_headers(response):
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['X-Frame-Options'] = 'DENY'
        response.headers['X-XSS-Protection'] = '1; mode=block'
        return response

    from app.routes import main
    app.register_blueprint(main)

    return app
