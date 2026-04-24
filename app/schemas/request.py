from typing import List
from pydantic import BaseModel, Field


class Study(BaseModel):
    study_id: str
    study_description: str
    study_date: str | None = None


class Case(BaseModel):
    case_id: str
    patient_id: str | None = None
    patient_name: str | None = None
    current_study: Study
    prior_studies: List[Study] = Field(default_factory=list)


class PredictionRequest(BaseModel):
    challenge_id: str | None = None
    schema_version: int | None = None
    generated_at: str | None = None
    cases: List[Case]