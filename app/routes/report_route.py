from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.controllers.report_controller import (
    create_report, list_reports, update_report,
    delete_report, export_reports_to_excel, report_statistics
)
from app.auth_decorators import roles_required

report_bp = Blueprint('report', __name__, url_prefix='/reports')


# Crear reporte
@report_bp.route('/', methods=['POST'])
@jwt_required()
def create():
    current_user_id = get_jwt_identity()
    data = request.get_json()
    return create_report(data, current_user_id)


# Listar reportes
@report_bp.route('/', methods=['GET'])
@jwt_required()
def get_reports():
    return list_reports()


# Actualizar reporte
@report_bp.route('/<int:report_id>', methods=['PUT'])
@jwt_required()
def update(report_id):
    data = request.get_json()
    return update_report(report_id, data)


# Eliminar reporte
@report_bp.route('/<int:report_id>', methods=['DELETE'])
@jwt_required()
def delete(report_id):
    return delete_report(report_id)


# Exportar reportes (solo admin o superadmin)
@report_bp.route('/export', methods=['GET'])
@jwt_required()
@roles_required('Admin', 'SuperAdmin')
def export_excel():
    return export_reports_to_excel()


# Ver estadísticas (solo admin o superadmin)
@report_bp.route('/statistics', methods=['GET'])
@jwt_required()
@roles_required('Admin', 'SuperAdmin')
def statistics():
    return report_statistics()
