from flask import Blueprint, request
from app.controllers.report_controller import ReportController

report_bp = Blueprint("reports", __name__, url_prefix="/reports")

@report_bp.get("/get-all")
def get_reports():
    return ReportController.get_all_reports()

@report_bp.get("/<int:report_id>")
def get_report(report_id):
    return ReportController.get_report(report_id)

@report_bp.post("/create")
def create_report():
    data = request.json
    return ReportController.create_report(data)

@report_bp.put("/update/<int:report_id>/status")
def update_status(report_id):
    data = request.json
    return ReportController.update_status(
        report_id,
        data["newStatus"]
    )

@report_bp.delete("/delete/<int:report_id>")
def delete_report(report_id):
    return ReportController.delete_report(report_id)
