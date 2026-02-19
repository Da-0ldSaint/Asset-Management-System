from extensions import db, login_manager
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class User(db.Model, UserMixin):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default='user') # 'admin' or 'user'

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Asset(db.Model):
    __tablename__ = 'assets'
    id = db.Column(db.Integer, primary_key=True)
    asset_id = db.Column(db.String(50), unique=True, nullable=False)
    description = db.Column(db.String(255), nullable=False)
    purchase_date = db.Column(db.Date, nullable=False)
    cost = db.Column(db.Numeric(10, 2), nullable=False)
    purchased_from = db.Column(db.String(100))
    model = db.Column(db.String(100))
    brand = db.Column(db.String(100))
    serial_number = db.Column(db.String(100))
    site = db.Column(db.String(100))
    location = db.Column(db.String(100))
    category = db.Column(db.String(50))
    department = db.Column(db.String(50))
    photo = db.Column(db.String(255)) # Store filename

    def to_dict(self):
        return {
            'id': self.id,
            'asset_id': self.asset_id,
            'description': self.description,
            'purchase_date': self.purchase_date.isoformat() if self.purchase_date else None,
            'cost': float(self.cost),
            'brand': self.brand,
            'model': self.model,
            'category': self.category
        }
