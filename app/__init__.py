
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from config import config
 
db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message = 'Please log in to access this page.'
login_manager.login_message_category = 'info'
 
def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])
 
    # Init extensions
    db.init_app(app)
    login_manager.init_app(app)
 
    # Register blueprints
    from app.routes.auth import auth_bp
    from app.routes.dashboard import dashboard_bp
    from app.routes.inventory import inventory_bp
    from app.routes.orders import orders_bp
    from app.routes.customers import customers_bp
    from app.routes.inbox import inbox_bp
 
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(inventory_bp)
    app.register_blueprint(orders_bp)
    app.register_blueprint(customers_bp)
    app.register_blueprint(inbox_bp)
 
    # Create tables
    with app.app_context():
        db.create_all()
 
    return app