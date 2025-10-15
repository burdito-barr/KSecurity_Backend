from app.models.report import Report
from app.database.db import db
from flask import jsonify, send_file
from io import BytesIO
import pandas as pd

# Crear reporte
def create_report(data, current_user_id):
    title = data.get('title')
    description = data.get('description')
    level = data.get('level')
    camera_id = data.get('camera_id')

    if not all([title, description, level]):
        return jsonify({"error": "Faltan campos obligatorios"}), 400

    new_report = Report(
        title=title,
        description=description,
        level=level,
        camera_id=camera_id,
        user_id=current_user_id
    )
    db.session.add(new_report)
    db.session.commit()

    return jsonify({"message": "Reporte creado correctamente", "report": new_report.to_dict()}), 201


# Listar reportes
def list_reports():
    reports = Report.query.all()
    return jsonify([r.to_dict() for r in reports]), 200


# Actualizar reporte
def update_report(report_id, data):
    report = Report.query.get(report_id)
    if not report:
        return jsonify({"error": "Reporte no encontrado"}), 404

    report.title = data.get("title", report.title)
    report.description = data.get("description", report.description)
    report.level = data.get("level", report.level)
    report.camera_id = data.get("camera_id", report.camera_id)

    db.session.commit()
    return jsonify({"message": "Reporte actualizado", "report": report.to_dict()}), 200


# Eliminar reporte
def delete_report(report_id):
    report = Report.query.get(report_id)
    if not report:
        return jsonify({"error": "Reporte no encontrado"}), 404

    db.session.delete(report)
    db.session.commit()
    return jsonify({"message": "Reporte eliminado correctamente"}), 200


# Exportar a Excel
def export_reports_to_excel():
    reports = Report.query.all()
    if not reports:
        return jsonify({"error": "No hay reportes disponibles"}), 404

    data = [r.to_dict() for r in reports]
    df = pd.DataFrame(data)

    output = BytesIO()
    with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
        df.to_excel(writer, index=False, sheet_name='Reportes')

    output.seek(0)
    return send_file(output, download_name="reportes.xlsx", as_attachment=True)


# Estadísticas de reportes por nivel
def report_statistics():
    levels = ['Alta', 'Media', 'Baja']
    stats = {}
    for level in levels:
        stats[level] = Report.query.filter_by(level=level).count()

    return jsonify({
        "total": sum(stats.values()),
        "por_nivel": stats
    }), 200
