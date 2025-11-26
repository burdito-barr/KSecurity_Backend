from app.models.camera import Camera
from app.database.db import db
from datetime import datetime
from app.controllers.events_controller import create_audit_event


class CameraController:

    def get_all(self):
        cameras = Camera.query.all()
        return [cam.to_dict() for cam in cameras]

    def get_by_id(self, id):
        camera = Camera.query.get(id)
        if not camera:
            return None
        return camera.to_dict()

    def create(self, data):
        new_camera = Camera(
            name=data["name"],
            ip=data["ip"],
            area=data["area"],
            status=data.get("status", "connected"),
            last_seen=datetime.utcnow()
        )
        db.session.add(new_camera)
        db.session.commit()
        return new_camera.to_dict()

    def update(self, id, data):
        camera = Camera.query.get(id)
        if not camera:
            return None

        camera.name = data.get("name", camera.name)
        camera.ip = data.get("ip", camera.ip)
        camera.area = data.get("area", camera.area)
        camera.status = data.get("status", camera.status)
        camera.last_seen = datetime.utcnow()

        db.session.commit()
        return camera.to_dict()

    def delete(self, id):
        camera = Camera.query.get(id)
        if not camera:
            return False
        
        create_audit_event(
            user_id=current_user,
            action="eliminó",
            target=f"cámara {camera.name}",
            type_event="camera-remove",
            camera_id=camera.id
                )


        db.session.delete(camera)
        db.session.commit()
        return True
