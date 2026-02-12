import os
import shutil
from pathlib import Path
from datetime import datetime, timedelta
from typing import List
from app.config import TEMP_DIR, DOWNLOADS_DIR, CLIPS_DIR, FILE_RETENTION_HOURS

class FileManager:
    @staticmethod
    def get_task_download_dir(task_id: str) -> Path:
        task_dir = DOWNLOADS_DIR / task_id
        task_dir.mkdir(exist_ok=True)
        return task_dir
    
    @staticmethod
    def get_task_clips_dir(task_id: str) -> Path:
        task_dir = CLIPS_DIR / task_id
        task_dir.mkdir(exist_ok=True)
        return task_dir
    
    @staticmethod
    def cleanup_task_files(task_id: str):
        download_dir = DOWNLOADS_DIR / task_id
        clips_dir = CLIPS_DIR / task_id
        
        if download_dir.exists():
            shutil.rmtree(download_dir)
        
        if clips_dir.exists():
            shutil.rmtree(clips_dir)
    
    @staticmethod
    def cleanup_old_files():
        cutoff_time = datetime.now() - timedelta(hours=FILE_RETENTION_HOURS)
        
        for task_dir in DOWNLOADS_DIR.iterdir():
            if task_dir.is_dir():
                if datetime.fromtimestamp(task_dir.stat().st_mtime) < cutoff_time:
                    shutil.rmtree(task_dir)
        
        for task_dir in CLIPS_DIR.iterdir():
            if task_dir.is_dir():
                if datetime.fromtimestamp(task_dir.stat().st_mtime) < cutoff_time:
                    shutil.rmtree(task_dir)
    
    @staticmethod
    def get_file_size(file_path: Path) -> int:
        return file_path.stat().st_size if file_path.exists() else 0
    
    @staticmethod
    def list_task_clips(task_id: str) -> List[Path]:
        clips_dir = CLIPS_DIR / task_id
        if not clips_dir.exists():
            return []
        return sorted(clips_dir.glob("*.mp4"))
