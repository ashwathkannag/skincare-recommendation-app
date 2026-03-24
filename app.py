from flask import Flask, render_template
from flask_bcrypt import Bcrypt
from flask_wtf.csrf import CSRFProtect
from models import db, User, Product  # Import db from models, avoid multiple instances
from database import get_db

# Initialize other extensions
bcrypt = Bcrypt()
csrf = CSRFProtect()


def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///skincare.db'
    app.config['SECRET_KEY'] = 'your_secret_key'
    UPLOAD_FOLDER = 'static/images/'
    app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

    # Initialize extensions with app
    db.init_app(app)
    bcrypt.init_app(app)
    csrf.init_app(app)

    # Import and register blueprints
    from admin_routes import admin_bp
    from user_routes import user_bp

    app.register_blueprint(admin_bp, url_prefix='/admin')
    app.register_blueprint(user_bp)

    # Define routes for navigation
    @app.route('/')
    def home():
        return render_template('home.html')

    @app.route('/products')
    def products():
        return render_template('products.html')

    @app.route('/quiz')
    def quiz():
        return render_template('quiz.html')

    @app.route('/cart')
    def cart():
        return render_template('cart.html')


    with app.app_context():
        db.create_all()  # Ensure tables are created within the app context

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)

