from flask import Flask
from config import config
from extensions import db, login_manager, csrf, mail, migrate, limiter, cache, moment
import os


def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)
    mail.init_app(app)
    migrate.init_app(app, db)
    limiter.init_app(app)
    cache.init_app(app)
    moment.init_app(app)

    # Ensure uploads folder exists
    uploads = app.config.get('UPLOAD_FOLDER', 'static/uploads')
    os.makedirs(uploads, exist_ok=True)

    # Register blueprints
    from routes.main import main_bp
    from routes.feedback import feedback_bp
    from routes.contact import contact_bp
    from routes.auth import auth_bp
    from routes.admin import admin_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(feedback_bp, url_prefix='/feedback')
    app.register_blueprint(contact_bp, url_prefix='/contact')
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(admin_bp, url_prefix='/admin')

    # Create DB tables
    with app.app_context():
        import models  # noqa: F401
        db.create_all()
        _create_default_admin(app)

    # Register error handlers
    register_error_handlers(app)

    return app


def _create_default_admin(app):
    """Create a default admin user if none exists."""
    from models import User
    if not User.query.first():
        admin = User(username='admin', email='admin@college.edu', role='superadmin')
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
        print("[OK] Default admin created: username=admin, password=admin123")


def register_error_handlers(app):
    from flask import render_template

    @app.errorhandler(404)
    def not_found(e):
        return render_template('errors/404.html'), 404

    @app.errorhandler(403)
    def forbidden(e):
        return render_template('errors/403.html'), 403

    @app.errorhandler(500)
    def server_error(e):
        return render_template('errors/500.html'), 500

    @app.errorhandler(429)
    def ratelimit_error(e):
        return render_template('errors/429.html'), 429


# ─── Entry Point ────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    app = create_app('development')
    app.run(debug=True, host='0.0.0.0', port=5000)
