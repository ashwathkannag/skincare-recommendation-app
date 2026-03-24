from flask import Flask
from models import db, Admin

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///skincare.db'
db.init_app(app)

with app.app_context():
    db.create_all()
    
    # Create a default admin user if not exists
    if not Admin.query.first():
        default_admin = Admin(username='admin', password='admin123')
        db.session.add(default_admin)
        db.session.commit()
    
    print("Database setup complete with default admin account.")
