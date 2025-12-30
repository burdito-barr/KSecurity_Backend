from flask import jsonify
from app.models.report import Report
from app.database.db import db
from flask_jwt_extended import current_user
from app.controllers.audi_controller import create_log

class ReportController:

    @staticmethod
    def get_all_reports():
        reports = Report.query.all()
        return jsonify([r.to_json() for r in reports]), 200

    @staticmethod
    def get_report(report_id):
        report = Report.query.get(report_id)
        if not report:
            return jsonify({"message": "Reporte no encontrado"}), 404
        return jsonify(report.to_json()), 200

    @staticmethod
    def create_report(data):

        report = Report(
            title=data.get("title"),
            violence_level=data.get("violenceLevel") or data.get("violence_level"),
            urgency=data.get("urgency"),
            status=data.get("status", "pendiente"), 
            location=data.get("location"),
            description=data.get("description"),
            camera_id=data.get("camera_id")
        )

        db.session.add(report)
        db.session.commit()

        # Auditoría
        create_log(
            user_name=current_user.name,
            action="creó",
            target=f"reporte #{report.id}",
            type="report-add",
            created_by=current_user.id,
            camera_id=report.camera_id
        )

        return jsonify(report.to_json()), 201


    @staticmethod
    def update_status(report_id, new_status):
        report = Report.query.get(report_id)
        if not report:
            return jsonify({"message": "Reporte no encontrado"}), 404

        report.status = new_status
        db.session.commit()

        # Auditoría
        create_log(
            user_name=current_user.name,
            action="actualizó estado de",
            target=f"reporte #{report.id}",
            type="report-update",
            created_by=current_user.id,
            camera_id=report.camera_id
        )

        return jsonify(report.to_json()), 200


def delete_report(report_id):
    report = Report.query.get(report_id)

    if not report:
        return jsonify({"message": "Reporte no encontrado"}), 404

    # Auditoría
    create_log(
        user_name=current_user.name,
        action="eliminó",
        target=f"reporte #{report_id}",
        type="report-delete",
        created_by=current_user.id,
        camera_id=report.camera_id
    )

    db.session.delete(report)
    db.session.commit()

    return jsonify({"message": "Reporte eliminado correctamente"}), 200
