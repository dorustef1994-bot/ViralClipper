import yt_dlp
from pathlib import Path
from typing import Dict, Tuple
from app.models import VideoMetadata

class VideoDownloader:
    def __init__(self, output_dir: Path):
        self.output_dir = output_dir
        self.output_template = str(output_dir / "video.%(ext)s")
    
    def download(self, youtube_url: str) -> Tuple[Path, VideoMetadata]:
        ydl_opts = {
            'format': 'bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/best[height<=1080][ext=mp4]/best',
            'outtmpl': self.output_template,
            'quiet': False,
            'no_warnings': False,
            'extract_flat': False,
            'writesubtitles': False,
            'writeautomaticsub': False,
            'merge_output_format': 'mp4',
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(youtube_url, download=True)
            
            video_file = self.output_dir / f"video.{info.get('ext', 'mp4')}"
            
            if not video_file.exists():
                for possible_file in self.output_dir.glob("video.*"):
                    video_file = possible_file
                    break
            
            metadata = VideoMetadata(
                title=info.get('title', 'Unknown'),
                duration=info.get('duration', 0),
                description=info.get('description', '')
            )
            
            return video_file, metadata
    
    def validate_url(self, url: str) -> bool:
        youtube_patterns = [
            'youtube.com/watch',
            'youtu.be/',
            'youtube.com/shorts/',
            'youtube.com/embed/'
        ]
        return any(pattern in url for pattern in youtube_patterns)
