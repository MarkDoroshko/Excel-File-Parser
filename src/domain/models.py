from pydantic import BaseModel


class RawRow(BaseModel):
    A: str | None
    B: str | None
    C: str | None
    D: str | None
    E: str | None
    F: str | None
    G: str | None
    H: str | None


class ProcessedRow(BaseModel):
    A: str | None
    B: str | None
    C: str | None
    D: str | None
    E: str | None
    F: str | None
    G: str | None
    H: str | None
