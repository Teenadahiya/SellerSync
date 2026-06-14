from app import db, login_manager
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
 
class Seller(UserMixin, db.Model):
    __tablename__ = 'sellers'
 
    id = db.Column(db.Integer, primary_key=True)
    # Auth
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    # Shop info
    name = db.Column(db.String(100), nullable=False)
    shop_name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20))
    profile_photo = db.Column(db.String(255))
    # Instagram (filled in Week 4)
    instagram_id = db.Column(db.String(100))
    instagram_username = db.Column(db.String(100))
    instagram_access_token = db.Column(db.Text)
    instagram_token_expires = db.Column(db.DateTime)
    # Plan
    plan = db.Column(db.String(20), default='free')  # free, growth, pro
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)
 
    # Relationships
    products = db.relationship('Product', backref='seller', lazy='dynamic')
    orders = db.relationship('Order', backref='seller', lazy='dynamic')
    customers = db.relationship('Customer', backref='seller', lazy='dynamic')
 
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
 
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
 
    @property
    def instagram_connected(self):
        return self.instagram_access_token is not None
 
    def __repr__(self):
        return f'<Seller {self.email}>'
 
@login_manager.user_loader
def load_user(user_id):
    return Seller.query.get(int(user_id))
 