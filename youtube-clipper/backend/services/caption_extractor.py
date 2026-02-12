import re
import json
from pathlib import Path
from typing import List, Dict, Optional
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound
import yt_dlp

class CaptionExtractor:
    def __init__(self, video_path: Path, youtube_url: str):
        self.video_path = video_path
        self.youtube_url = youtube_url
        self.video_id = self._extract_video_id(youtube_url)
    
    def _extract_video_id(self, url: str) -> Optional[str]:
        patterns = [
            r'(?:v=|\/)([0-9A-Za-z_-]{11}).*',
            r'(?:embed\/)([0-9A-Za-z_-]{11})',
            r'(?:watch\?v=)([0-9A-Za-z_-]{11})',
            r'youtu\.be\/([0-9A-Za-z_-]{11})'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        return None
    
    def extract(self) -> List[Dict]:
        captions = None
        method_used = None
        
        if self.video_id:
            captions = self._try_youtube_transcript_api()
            if captions:
                method_used = "youtube-transcript-api"
        
        if not captions:
            captions = self._try_yt_dlp_subtitles()
            if captions:
                method_used = "yt-dlp"
        
        if not captions:
            captions = self._try_faster_whisper()
            if captions:
                method_used = "faster-whisper"
        
        if not captions:
            raise Exception("Failed to extract captions using all available methods")
        
        print(f"Captions extracted using: {method_used}")
        return self._normalize_captions(captions)
    
    def _try_youtube_transcript_api(self) -> Optional[List[Dict]]:
        if not self.video_id:
            return None
        
        try:
            transcript_list = YouTubeTranscriptApi.list_transcripts(self.video_id)
            
            try:
                transcript = transcript_list.find_generated_transcript(['en'])
            except:
                try:
                    transcript = transcript_list.find_transcript(['en'])
                except:
                    transcripts = list(transcript_list)
                    if transcripts:
                        transcript = transcripts[0]
                    else:
                        return None
            
            captions = transcript.fetch()
            return [{"text": c["text"], "start": c["start"], "duration": c["duration"]} for c in captions]
        
        except (TranscriptsDisabled, NoTranscriptFound, Exception) as e:
            print(f"YouTube Transcript API failed: {e}")
            return None
    
    def _try_yt_dlp_subtitles(self) -> Optional[List[Dict]]:
        try:
            ydl_opts = {
                'skip_download': True,
                'writeautomaticsub': True,
                'writesubtitles': True,
                'subtitleslangs': ['en'],
                'subtitlesformat': 'json3',
                'quiet': True,
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(self.youtube_url, download=False)
                
                if 'automatic_captions' in info and 'en' in info['automatic_captions']:
                    subs = info['automatic_captions']['en']
                    for sub in subs:
                        if sub['ext'] == 'json3':
                            return self._parse_json3_subtitles(sub['url'])
                
                if 'subtitles' in info and 'en' in info['subtitles']:
                    subs = info['subtitles']['en']
                    for sub in subs:
                        if sub['ext'] == 'json3':
                            return self._parse_json3_subtitles(sub['url'])
            
            return None
        except Exception as e:
            print(f"yt-dlp subtitles extraction failed: {e}")
            return None
    
    def _parse_json3_subtitles(self, url: str) -> List[Dict]:
        import urllib.request
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read().decode())
            captions = []
            for event in data.get('events', []):
                if 'segs' in event:
                    text = ''.join(seg.get('utf8', '') for seg in event['segs'])
                    captions.append({
                        "text": text,
                        "start": event.get('tStartMs', 0) / 1000.0,
                        "duration": event.get('dDurationMs', 0) / 1000.0
                    })
            return captions
    
    def _try_faster_whisper(self) -> Optional[List[Dict]]:
        try:
            from faster_whisper import WhisperModel
            
            print("Loading Whisper model (this may take a while on first run)...")
            model = WhisperModel("base", device="cpu", compute_type="int8")
            
            segments, info = model.transcribe(str(self.video_path), language="en")
            
            captions = []
            for segment in segments:
                captions.append({
                    "text": segment.text.strip(),
                    "start": segment.start,
                    "duration": segment.end - segment.start
                })
            
            return captions if captions else None
        
        except ImportError:
            print("faster-whisper not available, skipping")
            return None
        except Exception as e:
            print(f"faster-whisper failed: {e}")
            return None
    
    def _normalize_captions(self, captions: List[Dict]) -> List[Dict]:
        normalized = []
        for caption in captions:
            text = caption.get("text", "").strip()
            if not text:
                continue
            
            normalized.append({
                "text": text,
                "start": float(caption.get("start", 0)),
                "end": float(caption.get("start", 0)) + float(caption.get("duration", 0)),
                "duration": float(caption.get("duration", 0))
            })
        
        return normalized
