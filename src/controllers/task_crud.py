from flask import request
from models.task import Task
from connection import collection as col


def get_all_task():
    all_data = col.find({}, {"_id": 0})
    return all_data.to_list()


def get_by_id(id: int):
    task_founded = {}
    all_data = col.find({}, {"_id": 0})
    for data in all_data:
        if data.get("id_task") == id:
            task_founded = data
    return task_founded


def create_task():
    data = request.get_json()
    required_fields = ["id_task", "title", "description", "status"]
    missing_fields = [field for field in required_fields if field not in data]
    if missing_fields:
        return {"error": f"Datos que faltan: {', '.join(missing_fields)}"}, 400
    try:
        task = Task(**data)
    except Exception as e:
        return {"error": f"Datos invalidos: {str(e)}"}, 400
    result = col.insert_one(task.model_dump())
    if not result.acknowledged:
        return {"error": "No se pudo agregar la tarea."}, 500
    return {"mensaje": "se agrego la tarea!"}


def update_task(id: int):
    task = request.get_json()
    title = task.get("title")
    description = task.get("description")
    status = task.get("status")
    update = {"$set": {"title": title, "description": description, "status": status}}
    id_filter = {"id_task": id}
    res = col.update_one(id_filter, update)
    if res.matched_count == 0:
        return {"error": "Tarea no encontrada."}, 404
    return {"mensaje": "Tarea actualizada correctamente."}


def delete_task(id: int):
    res = col.delete_one({"id_task": id})
    if res.deleted_count == 0:
        return {"error": "Tarea no encontrada."}, 404
    return {"mensaje": f"Tarea eliminada: {res.deleted_count}"}
