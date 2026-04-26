from flask import Blueprint, jsonify, request
from app.services.analysis import AnalysisService

sales_bp = Blueprint('sales', __name__)


@sales_bp.route('/dashboard', methods=['GET'])
def dashboard():
    service = AnalysisService()
    try:
        kpi = service.get_dashboard_kpi()
        trend = service.get_trend_30_days()
        category = service.get_category_pie()
        return jsonify({
            'code': 200,
            'data': {'kpi': kpi, 'trend': trend, 'category': category}
        })
    finally:
        service.close()


@sales_bp.route('/trend', methods=['GET'])
def trend():
    granularity = request.args.get('granularity', 'month')
    months = request.args.get('months', 12, type=int)
    service = AnalysisService()
    try:
        data = service.get_trend_by_granularity(granularity, months)
        return jsonify({'code': 200, 'data': data})
    finally:
        service.close()


@sales_bp.route('/yoy', methods=['GET'])
def yoy():
    months = request.args.get('months', 12, type=int)
    service = AnalysisService()
    try:
        data = service.get_yoy_comparison(months)
        return jsonify({'code': 200, 'data': data})
    finally:
        service.close()
