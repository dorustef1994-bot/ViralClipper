from pydantic import BaseModel, HttpUrl, Field
from typing import List, Optional
from enum import Enum

class ProcessingStatus(str, Enum):
    PENDING = "pending"
    DOWNLOADING = "downloading"
    EXTRACTING_CAPTIONS = "extracting_captions"
    DETECTING_MOMENTS = "detecting_moments"
    GENERATING_CLIPS = "generating_clips"
    COMPLETED = "completed"
    FAILED = "failed"

class ProcessRequest(BaseModel):
    youtube_url: str = Field(..., description="YouTube video URL")

class ProcessResponse(BaseModel):
    task_id: str
    status: ProcessingStatus
    message: str

class StatusResponse(BaseModel):
    task_id: str
    status: ProcessingStatus
    progress: int = Field(..., ge=0, le=100)
    current_step: str
    message: str
    error: Optional[str] = None

class Clip(BaseModel):
    clip_id: str
    start_time: float
    end_time: float
    duration: float
    score: float
    caption_snippet: str
    file_path: str
    file_url: str

class ClipsResponse(BaseModel):
    task_id: str
    clips: List[Clip]
    total_clips: int

class VideoMetadata(BaseModel):
    title: str
    duration: float
    description: Optional[str] = None
