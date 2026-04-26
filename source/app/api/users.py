from flask import Blueprint, jsonify, request
from app.services.analysis import AnalysisService

users_bp = Blueprint('users', __name__)


@users_bp.route('/frequency', methods=['GET'])
def frequency():
    service = AnalysisService()
    try:
        data = service.get_user_frequency()
        return jsonify({'code': 200, 'data': data})
    finally:
        service.close()


@users_bp.route('/rfm', methods=['GET'])
def rfm():
    service = AnalysisService()
    try:
        data = service.get_user_rfm()
        return jsonify({'code': 200, 'data': data})
    finally:
        service.close()


@users_bp.route('/type_ratio', methods=['GET'])
def type_ratio():
    service = AnalysisService()
    try:
        data = service.get_user_type_ratio()
        return jsonify({'code': 200, 'data': data})
    finally:
        service.close()


@users_bp.route('/repurchase', methods=['GET'])
def repurchase():
    months = request.args.get('months', 12, type=int)
    service = AnalysisService()
    try:
        data = service.get_monthly_repurchase(months)
        return jsonify({'code': 200, 'data': data})
    finally:
        service.close()
