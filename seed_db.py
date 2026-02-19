from app import app, db
from models import User, Asset
from datetime import date
import sys

def seed_data():
    with app.app_context():
        print("Creating database tables...")
        db.create_all()
        
        # Check if users exist
        if User.query.first():
            print("Database already seeded.")
            return

        print("Seeding Users...")
        admin = User(username='admin', role='admin')
        admin.set_password('admin123')
        
        user = User(username='user', role='user')
        user.set_password('user123')
        
        db.session.add(admin)
        db.session.add(user)
        
        print("Seeding Sample Assets...")
        asset1 = Asset(
            asset_id='NB-001',
            description='Dell XPS 15 Laptop',
            purchase_date=date(2023, 1, 15),
            cost=1500.00,
            purchased_from='Dell Store',
            model='XPS 15 9520',
            brand='Dell',
            serial_number='DEL123456',
            site='New York HQ',
            location='IT Department',
            category='IT Equipment',
            department='Engineering'
        )
        
        asset2 = Asset(
            asset_id='MN-101',
            description='LG 27 inch 4K Monitor',
            purchase_date=date(2023, 3, 10),
            cost=450.00,
            purchased_from='Amazon',
            model='27UP850',
            brand='LG',
            serial_number='LG987654',
            site='New York HQ',
            location='Design Studio',
            category='Peripherals',
            department='Design'
        )
        
        db.session.add(asset1)
        db.session.add(asset2)
        
        db.session.commit()
        print("Database seeded successfully!")

if __name__ == "__main__":
    try:
        seed_data()
    except Exception as e:
        print(f"Error seeding database: {e}")
        print("Ensure your MySQL server is running and configured in config.py")
