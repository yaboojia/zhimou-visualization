from flask import Blueprint, jsonify, request
from app.services.analysis import AnalysisService

region_bp = Blueprint('region', __name__)


@region_bp.route('/distribution', methods=['GET'])
def distribution():
    service = AnalysisService()
    try:
        data = service.get_region_distribution()
        return jsonify({'code': 200, 'data': data})
    finally:
        service.close()
