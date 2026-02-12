import subprocess
import uuid
from pathlib import Path
from typing import List, Dict
import re

class ClipGenerator:
    def __init__(self, video_path: Path, output_dir: Path):
        self.video_path = video_path
        self.output_dir = output_dir
    
    def generate_clips(self, segments: List[Dict]) -> List[Dict]:
        clips = []
        
        for i, segment in enumerate(segments):
            clip_id = str(uuid.uuid4())
            output_file = self.output_dir / f"clip_{i+1}_{clip_id}.mp4"
            
            self._create_clip_with_captions(
                segment['start'],
                segment['end'],
                segment['captions'],
                output_file
            )
            
            clips.append({
                'clip_id': clip_id,
                'index': i + 1,
                'start_time': segment['start'],
                'end_time': segment['end'],
                'duration': segment['duration'],
                'score': segment['score'],
                'caption_snippet': segment['caption_text'][:100],
                'file_path': str(output_file),
                'captions': segment['captions']
            })
        
        return clips
    
    def _create_clip_with_captions(self, start: float, end: float, captions: List[Dict], output_file: Path):
        duration = end - start
        
        temp_clip = self.output_dir / f"temp_{output_file.name}"
        
        cut_cmd = [
            'ffmpeg',
            '-y',
            '-ss', str(start),
            '-i', str(self.video_path),
            '-t', str(duration),
            '-c:v', 'libx264',
            '-c:a', 'aac',
            '-preset', 'fast',
            '-crf', '23',
            str(temp_clip)
        ]
        
        try:
            subprocess.run(cut_cmd, check=True, capture_output=True, text=True)
        except subprocess.CalledProcessError as e:
            print(f"FFmpeg cut error: {e.stderr}")
            raise
        
        subtitles = self._create_subtitle_file(captions, start, output_file.parent)
        
        if subtitles and subtitles.exists():
            caption_cmd = [
                'ffmpeg',
                '-y',
                '-i', str(temp_clip),
                '-vf', f"subtitles={str(subtitles)}:force_style='FontName=Arial,FontSize=24,PrimaryColour=&HFFFFFF,OutlineColour=&H000000,Outline=2,BackColour=&H80000000,MarginV=50'",
                '-c:v', 'libx264',
                '-c:a', 'copy',
                '-preset', 'fast',
                '-crf', '23',
                str(output_file)
            ]
            
            try:
                subprocess.run(caption_cmd, check=True, capture_output=True, text=True)
                temp_clip.unlink()
                subtitles.unlink()
            except subprocess.CalledProcessError as e:
                print(f"FFmpeg caption error: {e.stderr}")
                temp_clip.rename(output_file)
                if subtitles.exists():
                    subtitles.unlink()
        else:
            temp_clip.rename(output_file)
    
    def _create_subtitle_file(self, captions: List[Dict], clip_start: float, output_dir: Path) -> Path:
        subtitle_file = output_dir / f"temp_subs_{uuid.uuid4()}.srt"
        
        with open(subtitle_file, 'w', encoding='utf-8') as f:
            for i, caption in enumerate(captions):
                adjusted_start = max(0, caption['start'] - clip_start)
                adjusted_end = max(0, caption['end'] - clip_start)
                
                f.write(f"{i + 1}\n")
                f.write(f"{self._format_timestamp(adjusted_start)} --> {self._format_timestamp(adjusted_end)}\n")
                f.write(f"{caption['text']}\n\n")
        
        return subtitle_file
    
    def _format_timestamp(self, seconds: float) -> str:
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)
        
        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"
    
    def _escape_text_for_drawtext(self, text: str) -> str:
        text = text.replace("\\", "\\\\")
        text = text.replace(":", "\\:")
        text = text.replace("'", "\\'")
        return text
