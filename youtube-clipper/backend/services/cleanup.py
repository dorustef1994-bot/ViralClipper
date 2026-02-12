import asyncio
from datetime import datetime, timedelta
from app.config import CLEANUP_INTERVAL_MINUTES
from utils.file_manager import FileManager

class CleanupService:
    def __init__(self):
        self.is_running = False
    
    async def start_periodic_cleanup(self):
        self.is_running = True
        while self.is_running:
            try:
                FileManager.cleanup_old_files()
                print(f"[{datetime.now()}] Cleanup completed")
            except Exception as e:
                print(f"Cleanup error: {e}")
            
            await asyncio.sleep(CLEANUP_INTERVAL_MINUTES * 60)
    
    def stop(self):
        self.is_running = False
