from typing import Literal
from pydantic import BaseModel, Field


class ActionItem(BaseModel):
    tarea: str = Field(description="Descripción concreta de la tarea a realizar")
    responsable: str = Field(description="Nombre del responsable, o 'Por definir' si no se asignó")
    fecha_limite: str = Field(description="Fecha en formato YYYY-MM-DD, o 'Por definir' si no hay fecha")
    prioridad: Literal["Alta", "Media", "Baja"] = Field(description="Nivel de prioridad según urgencia")


class MinutaReunion(BaseModel):
    resumen_ejecutivo: str = Field(description="Resumen claro de la reunión en 3 a 5 líneas")
    acuerdos: list[str] = Field(description="Lista de decisiones o acuerdos tomados")
    plan_de_accion: list[ActionItem] = Field(description="Lista de tareas con responsable y fecha")
    riesgos_y_bloqueos: list[str] = Field(description="Problemas, bloqueos o dependencias detectadas")