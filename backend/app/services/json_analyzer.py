"""
JSON analysis service to identify downloadable content
"""
import json
import re
from typing import List, Dict, Any
from app.models.schemas import AnalysisResult


class JSONAnalyzer:
    """Analyzes JSON files to identify downloadable content"""
    
    # URL patterns for videos and files
    VIDEO_URL_PATTERNS = [
        r'https?://(?:www\.)?(?:youtube\.com|youtu\.be|vimeo\.com|dailymotion\.com)',
        r'https?://.*\.(mp4|avi|mov|wmv|flv|webm|mkv)',
    ]
    
    FILE_URL_PATTERNS = [
        r'https?://.*\.(pdf|doc|docx|xls|xlsx|ppt|pptx|zip|rar|tar\.gz)',
    ]
    
    def __init__(self):
        self.video_pattern = re.compile('|'.join(self.VIDEO_URL_PATTERNS), re.IGNORECASE)
        self.file_pattern = re.compile('|'.join(self.FILE_URL_PATTERNS), re.IGNORECASE)
    
    def analyze(self, json_data: Dict[str, Any]) -> List[AnalysisResult]:
        """
        Analyze JSON data to identify downloadable content
        
        Args:
            json_data: Parsed JSON dictionary
            
        Returns:
            List of AnalysisResult objects
        """
        results = []
        self._traverse_json(json_data, results, path="")
        return results
    
    def _traverse_json(self, obj: Any, results: List[AnalysisResult], path: str):
        """
        Recursively traverse JSON structure to find URLs
        
        Args:
            obj: Current JSON object/value
            path: Current path in JSON structure
        """
        if isinstance(obj, dict):
            for key, value in obj.items():
                current_path = f"{path}.{key}" if path else key
                
                # Check if value is a URL
                if isinstance(value, str):
                    self._check_url(value, key, results, current_path)
                
                # Recursively traverse
                self._traverse_json(value, results, current_path)
        
        elif isinstance(obj, list):
            for idx, item in enumerate(obj):
                current_path = f"{path}[{idx}]"
                self._traverse_json(item, results, current_path)
    
    def _check_url(self, value: str, key: str, results: List[AnalysisResult], path: str):
        """
        Check if a string value is a URL and determine its type
        
        Args:
            value: String value to check
            key: JSON key name
            path: Full path in JSON structure
        """
        value_lower = value.lower()
        
        # Check for video URLs
        if self.video_pattern.search(value):
            name = self._extract_name(key, value, path)
            results.append(AnalysisResult(
                video_name=name,
                download_type="video",
                url=value,
                metadata={"path": path, "key": key}
            ))
        
        # Check for file URLs
        elif self.file_pattern.search(value):
            name = self._extract_name(key, value, path)
            results.append(AnalysisResult(
                video_name=name,
                download_type="file",
                url=value,
                metadata={"path": path, "key": key}
            ))
    
    def _extract_name(self, key: str, url: str, path: str) -> str:
        """
        Extract a meaningful name from key, URL, or path
        
        Args:
            key: JSON key
            url: URL string
            path: Full path in JSON
            
        Returns:
            Extracted name
        """
        # Try to use key if it's meaningful
        if key and key not in ['url', 'link', 'href', 'src']:
            return key.replace('_', ' ').replace('-', ' ').title()
        
        # Extract from URL
        if '/' in url:
            filename = url.split('/')[-1].split('?')[0]
            if filename and '.' in filename:
                return filename
        
        # Use path as fallback
        return path.split('.')[-1] if '.' in path else path or "Unnamed"
