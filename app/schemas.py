from pydantic import BaseModel
from typing import List

class JobCreate(BaseModel):
    title: str
    description: str
    requiredSkills: List[str]

class JobResponse(JobCreate):
    id: int
