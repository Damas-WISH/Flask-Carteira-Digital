from flask import Flask, redirect, url_for
from config import Config
from extensions import db, login_manager
from auth.routes import auth_bp
from transactions.routes import tx_bp
from dashboard.routes import dashboard_bp
from models import User, Transaction

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # extensions
    db.init_app(app)
    login_manager.init_app(app)

    # blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(tx_bp)
    app.register_blueprint(dashboard_bp)

    @app.route('/')
    def index():
        return redirect(url_for('dashboard.index'))

    return app

if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        db.create_all()
    app.run(debug=True)
