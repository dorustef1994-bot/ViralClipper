import re
from typing import List, Dict, Tuple
from app.config import (
    VIRAL_KEYWORDS, VIRAL_KEYWORD_SCORES, PUNCTUATION_SCORES,
    IDEAL_SENTENCE_MIN_WORDS, IDEAL_SENTENCE_MAX_WORDS,
    MIN_CLIP_DURATION, MAX_CLIP_DURATION, MIN_CLIPS, MAX_CLIPS,
    MIN_GAP_BETWEEN_CLIPS
)

class ViralDetector:
    def __init__(self, captions: List[Dict], video_duration: float):
        self.captions = captions
        self.video_duration = video_duration
    
    def detect_viral_moments(self) -> List[Dict]:
        segments = self._generate_segments()
        scored_segments = self._score_segments(segments)
        selected_segments = self._select_best_segments(scored_segments)
        
        return selected_segments
    
    def _generate_segments(self) -> List[Dict]:
        segments = []
        
        for duration in range(MIN_CLIP_DURATION, MAX_CLIP_DURATION + 1, 5):
            for i, caption in enumerate(self.captions):
                start_time = caption['start']
                end_time = start_time + duration
                
                if end_time > self.video_duration:
                    break
                
                segment_captions = self._get_captions_in_range(start_time, end_time)
                
                if segment_captions:
                    segments.append({
                        'start': start_time,
                        'end': end_time,
                        'duration': duration,
                        'captions': segment_captions
                    })
        
        return segments
    
    def _get_captions_in_range(self, start: float, end: float) -> List[Dict]:
        result = []
        for caption in self.captions:
            if caption['start'] >= start and caption['end'] <= end:
                result.append(caption)
            elif caption['start'] < end and caption['end'] > start:
                result.append(caption)
        return result
    
    def _score_segments(self, segments: List[Dict]) -> List[Dict]:
        scored_segments = []
        
        for segment in segments:
            score = self._calculate_segment_score(segment)
            segment['score'] = score
            segment['caption_text'] = ' '.join(c['text'] for c in segment['captions'])
            scored_segments.append(segment)
        
        scored_segments.sort(key=lambda x: x['score'], reverse=True)
        return scored_segments
    
    def _calculate_segment_score(self, segment: Dict) -> float:
        score = 0.0
        full_text = ' '.join(c['text'] for c in segment['captions']).lower()
        
        for level, keywords in VIRAL_KEYWORDS.items():
            keyword_score = VIRAL_KEYWORD_SCORES[level]
            for keyword in keywords:
                if keyword in full_text:
                    count = full_text.count(keyword)
                    score += keyword_score * count
        
        for punct, punct_score in PUNCTUATION_SCORES.items():
            score += full_text.count(punct) * punct_score
        
        word_count = len(full_text.split())
        if word_count < IDEAL_SENTENCE_MIN_WORDS:
            score *= 0.7
        elif word_count > IDEAL_SENTENCE_MAX_WORDS * 3:
            score *= 0.8
        
        if '?' in full_text:
            score += 3
        
        if full_text.count('!') >= 2 or full_text.count('?') >= 2:
            score += 2
        
        start_position = segment['start'] / self.video_duration
        if start_position < 0.2:
            score *= 1.2
        elif start_position < 0.5:
            score *= 1.1
        
        return score
    
    def _select_best_segments(self, scored_segments: List[Dict]) -> List[Dict]:
        selected = []
        
        for segment in scored_segments:
            if len(selected) >= MAX_CLIPS:
                break
            
            if self._is_non_overlapping(segment, selected):
                selected.append(segment)
        
        if len(selected) < MIN_CLIPS and scored_segments:
            for segment in scored_segments:
                if len(selected) >= MIN_CLIPS:
                    break
                if segment not in selected:
                    selected.append(segment)
        
        selected.sort(key=lambda x: x['start'])
        
        return selected
    
    def _is_non_overlapping(self, segment: Dict, selected_segments: List[Dict]) -> bool:
        for selected in selected_segments:
            if abs(segment['start'] - selected['start']) < MIN_GAP_BETWEEN_CLIPS:
                return False
            
            if (segment['start'] < selected['end'] and segment['end'] > selected['start']):
                return False
        
        return True
