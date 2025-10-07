from flask import Blueprint
from controllers import task_crud


bp = Blueprint("tareas", __name__, url_prefix="/tareas")

@bp.route("/", methods=["GET"])
def get_all_tasks():
    return task_crud.get_all_task()

@bp.route("/<int:id_task>", methods=["GET"])
def get_task_by_id(id_task):
    return task_crud.get_by_id(id_task)

@bp.route("/nueva", methods=["POST"])
def create_task():
    return task_crud.create_task()


@bp.route("/<int:id_task>", methods=["PUT"])
def update_task(id_task):
    return task_crud.update_task(id_task)


@bp.route("/<int:id_task>", methods=["DELETE"])
def delete_task(id_task):
    return task_crud.delete_task(id_task)
