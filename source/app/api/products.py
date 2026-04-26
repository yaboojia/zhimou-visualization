from flask import Blueprint, jsonify, request
from app.services.analysis import AnalysisService

products_bp = Blueprint('products', __name__)


@products_bp.route('/rank', methods=['GET'])
def rank():
    top_n = request.args.get('top', 10, type=int)
    category_id = request.args.get('category', type=int)
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')

    service = AnalysisService()
    try:
        data = service.get_product_rank(top_n, category_id, start_date, end_date)
        return jsonify({'code': 200, 'data': data})
    finally:
        service.close()


@products_bp.route('/trend/<int:product_id>', methods=['GET'])
def trend(product_id):
    months = request.args.get('months', 12, type=int)
    service = AnalysisService()
    try:
        data = service.get_product_trend(product_id, months)
        return jsonify({'code': 200, 'data': data})
    finally:
        service.close()


@products_bp.route('/category_pie', methods=['GET'])
def category_pie():
    service = AnalysisService()
    try:
        data = service.get_category_pie()
        return jsonify({'code': 200, 'data': data})
    finally:
        service.close()


@products_bp.route('/category_trend', methods=['GET'])
def category_trend():
    months = request.args.get('months', 12, type=int)
    service = AnalysisService()
    try:
        data = service.get_category_trend(months)
        return jsonify({'code': 200, 'data': data})
    finally:
        service.close()
