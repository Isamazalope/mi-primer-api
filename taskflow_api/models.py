from pydantic import BaseModel, Field
from datetime import datetime
import uuid
from typing import Optional

# Modelo para la Tarea
class Task(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    createdAt: datetime = Field(default_factory=datetime.now)

# Modelo para la acción de Undo
class Action(BaseModel):
    description: str
    timestamp: datetime = Field(default_factory=datetime.now)