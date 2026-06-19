from enum import Enum

from pydantic import BaseModel, Field


class Game(str, Enum):
    APEX = "APEX"
    MONSTER_HUNTER_WILDS = "モンハンワイルズ"
    FF14 = "FF14"


class Resolution(str, Enum):
    FHD = "FHD"
    WQHD = "WQHD"
    UHD_4K = "4K"


class DiagnosisRequest(BaseModel):
    budget: int = Field(..., gt=0, description="予算（万円）")
    game: Game
    resolution: Resolution


class DiagnosisResponse(BaseModel):
    cpu: str
    gpu: str
    price: int
    expected_fps: int
