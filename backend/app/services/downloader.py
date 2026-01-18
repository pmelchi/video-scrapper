"""
Download service for videos and files
"""
import os
import subprocess
from pathlib import Path
from typing import Optional
import requests
from app.models.schemas import QueueEntry
from app.services.queue_manager import QueueManager


class Downloader:
    """Handles downloading of videos and files"""
    
    def __init__(self, download_dir: str, queue_manager: QueueManager):
        """
        Initialize downloader
        
        Args:
            download_dir: Directory to store downloaded files
            queue_manager: QueueManager instance
        """
        self.download_dir = Path(download_dir)
        self.queue_manager = queue_manager
        self.download_dir.mkdir(parents=True, exist_ok=True)
    
    def download(self, entry: QueueEntry) -> tuple[bool, Optional[str]]:
        """
        Download a file or video based on entry type
        
        Args:
            entry: QueueEntry to download
            
        Returns:
            Tuple of (success, error_message)
        """
        # Update status to in-progress
        self.queue_manager.update_status(entry.name, 'in-progress')
        
        try:
            if entry.type == 'video':
                return self._download_video(entry)
            else:
                return self._download_file(entry)
        
        except Exception as e:
            error_msg = str(e)
            self.queue_manager.update_status(entry.name, 'failed', error_msg)
            return False, error_msg
    
    def _download_video(self, entry: QueueEntry) -> tuple[bool, Optional[str]]:
        """Download video using yt-dlp"""
        try:
            # Create folder for video
            folder_path = self.download_dir / entry.folder
            folder_path.mkdir(parents=True, exist_ok=True)
            
            # Output path
            output_path = folder_path / entry.name
            
            # Run yt-dlp
            cmd = [
                'yt-dlp',
                '-o', str(output_path),
                entry.url
            ]
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=3600  # 1 hour timeout
            )
            
            if result.returncode == 0:
                self.queue_manager.update_status(entry.name, 'completed')
                return True, None
            else:
                error_msg = result.stderr or "Unknown yt-dlp error"
                self.queue_manager.update_status(entry.name, 'failed', error_msg)
                return False, error_msg
        
        except subprocess.TimeoutExpired:
            error_msg = "Download timeout exceeded"
            self.queue_manager.update_status(entry.name, 'failed', error_msg)
            return False, error_msg
        except Exception as e:
            error_msg = f"Video download error: {str(e)}"
            self.queue_manager.update_status(entry.name, 'failed', error_msg)
            return False, error_msg
    
    def _download_file(self, entry: QueueEntry) -> tuple[bool, Optional[str]]:
        """Download file using requests"""
        try:
            # Create folder for file
            folder_path = self.download_dir / entry.folder
            folder_path.mkdir(parents=True, exist_ok=True)
            
            # Output path
            output_path = folder_path / entry.name
            
            # Download with requests
            response = requests.get(entry.url, stream=True, timeout=3600)
            response.raise_for_status()
            
            # Write file
            with open(output_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            
            self.queue_manager.update_status(entry.name, 'completed')
            return True, None
        
        except requests.exceptions.RequestException as e:
            error_msg = f"File download error: {str(e)}"
            self.queue_manager.update_status(entry.name, 'failed', error_msg)
            return False, error_msg
        except Exception as e:
            error_msg = f"File download error: {str(e)}"
            self.queue_manager.update_status(entry.name, 'failed', error_msg)
            return False, error_msg
    
    def process_queue(self):
        """Process queue continuously (runs in background)"""
        while True:
            entry = self.queue_manager.get_next_pending()
            
            if entry:
                self.download(entry)
            else:
                # No pending entries, wait a bit
                import time
                time.sleep(5)
