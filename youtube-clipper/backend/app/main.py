from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path
import uuid
from typing import Dict
import asyncio
from contextlib import asynccontextmanager

from app.models import (
    ProcessRequest, ProcessResponse, StatusResponse, ClipsResponse,
    ProcessingStatus, Clip
)
from app.config import CORS_ORIGINS, CLIPS_DIR, BACKEND_HOST, BACKEND_PORT
from services.video_downloader import VideoDownloader
from services.caption_extractor import CaptionExtractor
from services.viral_detector import ViralDetector
from services.clip_generator import ClipGenerator
from services.cleanup import CleanupService
from utils.file_manager import FileManager

tasks: Dict[str, Dict] = {}

cleanup_service = CleanupService()

@asynccontextmanager
async def lifespan(app: FastAPI):
    cleanup_task = asyncio.create_task(cleanup_service.start_periodic_cleanup())
    yield
    cleanup_service.stop()
    cleanup_task.cancel()

app = FastAPI(
    title="ViralClip Maker API",
    description="Generate viral short clips from YouTube videos",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

CLIPS_DIR.mkdir(exist_ok=True)
app.mount("/clips", StaticFiles(directory=str(CLIPS_DIR)), name="clips")

@app.get("/")
async def root():
    return {
        "message": "ViralClip Maker API",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/api/health")
async def health_check():
    return {"status": "healthy"}

@app.post("/api/process", response_model=ProcessResponse)
async def process_video(request: ProcessRequest, background_tasks: BackgroundTasks):
    downloader = VideoDownloader(FileManager.get_task_download_dir("temp"))
    
    if not downloader.validate_url(request.youtube_url):
        raise HTTPException(status_code=400, detail="Invalid YouTube URL")
    
    task_id = str(uuid.uuid4())
    
    tasks[task_id] = {
        "status": ProcessingStatus.PENDING,
        "progress": 0,
        "current_step": "Initializing",
        "message": "Task created",
        "error": None,
        "clips": []
    }
    
    background_tasks.add_task(process_video_task, task_id, request.youtube_url)
    
    return ProcessResponse(
        task_id=task_id,
        status=ProcessingStatus.PENDING,
        message="Processing started"
    )

async def process_video_task(task_id: str, youtube_url: str):
    try:
        update_task_status(task_id, ProcessingStatus.DOWNLOADING, 10, "Downloading video", "Downloading video from YouTube...")
        
        download_dir = FileManager.get_task_download_dir(task_id)
        downloader = VideoDownloader(download_dir)
        video_path, metadata = downloader.download(youtube_url)
        
        update_task_status(task_id, ProcessingStatus.EXTRACTING_CAPTIONS, 30, "Extracting captions", "Extracting captions from video...")
        
        caption_extractor = CaptionExtractor(video_path, youtube_url)
        captions = caption_extractor.extract()
        
        if not captions:
            raise Exception("No captions found")
        
        update_task_status(task_id, ProcessingStatus.DETECTING_MOMENTS, 50, "Detecting viral moments", "Analyzing video for viral moments...")
        
        viral_detector = ViralDetector(captions, metadata.duration)
        viral_segments = viral_detector.detect_viral_moments()
        
        if not viral_segments:
            raise Exception("No viral moments detected")
        
        update_task_status(task_id, ProcessingStatus.GENERATING_CLIPS, 70, "Generating clips", f"Creating {len(viral_segments)} clips with captions...")
        
        clips_dir = FileManager.get_task_clips_dir(task_id)
        clip_generator = ClipGenerator(video_path, clips_dir)
        clips_data = clip_generator.generate_clips(viral_segments)
        
        clips = []
        for clip_data in clips_data:
            clip = Clip(
                clip_id=clip_data['clip_id'],
                start_time=clip_data['start_time'],
                end_time=clip_data['end_time'],
                duration=clip_data['duration'],
                score=clip_data['score'],
                caption_snippet=clip_data['caption_snippet'],
                file_path=clip_data['file_path'],
                file_url=f"/clips/{task_id}/clip_{clip_data['index']}_{clip_data['clip_id']}.mp4"
            )
            clips.append(clip)
        
        tasks[task_id]["clips"] = clips
        
        update_task_status(task_id, ProcessingStatus.COMPLETED, 100, "Completed", f"Successfully generated {len(clips)} clips!")
        
    except Exception as e:
        error_msg = str(e)
        print(f"Error processing task {task_id}: {error_msg}")
        update_task_status(task_id, ProcessingStatus.FAILED, 0, "Failed", f"Processing failed: {error_msg}", error=error_msg)

def update_task_status(task_id: str, status: ProcessingStatus, progress: int, step: str, message: str, error: str = None):
    if task_id in tasks:
        tasks[task_id].update({
            "status": status,
            "progress": progress,
            "current_step": step,
            "message": message,
            "error": error
        })

@app.get("/api/status/{task_id}", response_model=StatusResponse)
async def get_status(task_id: str):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    
    task = tasks[task_id]
    
    return StatusResponse(
        task_id=task_id,
        status=task["status"],
        progress=task["progress"],
        current_step=task["current_step"],
        message=task["message"],
        error=task.get("error")
    )

@app.get("/api/clips/{task_id}", response_model=ClipsResponse)
async def get_clips(task_id: str):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    
    task = tasks[task_id]
    
    if task["status"] != ProcessingStatus.COMPLETED:
        raise HTTPException(status_code=400, detail="Processing not completed yet")
    
    return ClipsResponse(
        task_id=task_id,
        clips=task["clips"],
        total_clips=len(task["clips"])
    )

@app.get("/api/download/{task_id}/{clip_id}")
async def download_clip(task_id: str, clip_id: str):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    
    task = tasks[task_id]
    
    clip = next((c for c in task["clips"] if c.clip_id == clip_id), None)
    
    if not clip:
        raise HTTPException(status_code=404, detail="Clip not found")
    
    file_path = clip.file_path
    
    if not file_path or not Path(file_path).exists():
        raise HTTPException(status_code=404, detail="Clip file not found")
    
    return FileResponse(
        path=file_path,
        media_type="video/mp4",
        filename=f"viral_clip_{clip_id}.mp4"
    )

@app.delete("/api/cleanup/{task_id}")
async def cleanup_task(task_id: str):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    
    FileManager.cleanup_task_files(task_id)
    del tasks[task_id]
    
    return {"message": "Task cleaned up successfully"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=BACKEND_HOST, port=BACKEND_PORT)
