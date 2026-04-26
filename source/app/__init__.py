from flask import Flask, render_template, jsonify
from flask_cors import CORS
from config import DATABASE_URL, SECRET_KEY


def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = SECRET_KEY
    app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['JSON_AS_ASCII'] = False

    CORS(app)

    # Initialize database
    from app.database import init_db
    init_db(app)

    # Register API blueprints
    from app.api.sales import sales_bp
    from app.api.products import products_bp
    from app.api.region import region_bp
    from app.api.users import users_bp

    app.register_blueprint(sales_bp, url_prefix='/api/sales')
    app.register_blueprint(products_bp, url_prefix='/api/products')
    app.register_blueprint(region_bp, url_prefix='/api/region')
    app.register_blueprint(users_bp, url_prefix='/api/users')

    @app.route('/')
    def index():
        return render_template('index.html')

    @app.route('/products')
    def products_page():
        return render_template('products.html')

    @app.route('/region')
    def region_page():
        return render_template('region.html')

    @app.route('/users')
    def users_page():
        return render_template('users.html')

    @app.route('/report')
    def report_page():
        return render_template('report.html')

    @app.errorhandler(404)
    def not_found(e):
        return jsonify({'code': 404, 'msg': 'API not found'}), 404

    @app.errorhandler(500)
    def server_error(e):
        return jsonify({'code': 500, 'msg': 'Internal server error'}), 500

    return app
