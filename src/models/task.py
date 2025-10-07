from datetime import datetime
from pydantic import BaseModel, Field
from enum import Enum


class StatusEnum(str, Enum):
    pendiente = "pendiente"
    en_progreso = "en progreso"
    completada = "completada"


class Task(BaseModel):
    id_task: int
    title: str
    description: str
    status: StatusEnum
    creation_date: datetime = Field(default_factory=datetime.now)
