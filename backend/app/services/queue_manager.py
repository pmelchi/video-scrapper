"""
Queue management service with file locking
"""
import json
import os
from datetime import datetime
from pathlib import Path
from typing import List, Optional
from filelock import FileLock, Timeout
from app.models.schemas import QueueEntry


class QueueManager:
    """Manages download queue with file locking"""
    
    def __init__(self, queue_file: str, completed_file: str, lock_timeout: int = 10):
        """
        Initialize queue manager
        
        Args:
            queue_file: Path to queue.json file
            completed_file: Path to completed.json file
            lock_timeout: Timeout for acquiring lock in seconds
        """
        self.queue_file = Path(queue_file)
        self.completed_file = Path(completed_file)
        self.lock_file = Path(f"{queue_file}.lock")
        self.lock_timeout = lock_timeout
        
        # Ensure directories exist
        self.queue_file.parent.mkdir(parents=True, exist_ok=True)
        self.completed_file.parent.mkdir(parents=True, exist_ok=True)
        
        # Initialize files if they don't exist
        self._initialize_files()
    
    def _initialize_files(self):
        """Initialize queue and completed files if they don't exist"""
        if not self.queue_file.exists():
            self._write_json_file(self.queue_file, [])
        
        if not self.completed_file.exists():
            self._write_json_file(self.completed_file, [])
    
    def _read_json_file(self, file_path: Path) -> List[dict]:
        """Read JSON file safely"""
        try:
            if file_path.exists() and file_path.stat().st_size > 0:
                with open(file_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            return []
        except (json.JSONDecodeError, IOError) as e:
            # Log error in production
            return []
    
    def _write_json_file(self, file_path: Path, data: List[dict]):
        """Write JSON file safely"""
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except IOError as e:
            # Log error in production
            raise
    
    def add_to_queue(self, entries: List[QueueEntry]) -> bool:
        """
        Add entries to the queue with file locking
        
        Args:
            entries: List of QueueEntry objects to add
            
        Returns:
            True if successful, False otherwise
        """
        lock = FileLock(self.lock_file, timeout=self.lock_timeout)
        
        try:
            with lock:
                queue = self._read_json_file(self.queue_file)
                
                # Convert entries to dict and add timestamps
                now = datetime.utcnow().isoformat() + 'Z'
                for entry in entries:
                    entry_dict = entry.model_dump()
                    entry_dict['added'] = now
                    entry_dict['last_update'] = now
                    entry_dict['status'] = 'new'
                    queue.append(entry_dict)
                
                self._write_json_file(self.queue_file, queue)
                return True
        
        except Timeout:
            return False
        except Exception:
            return False
    
    def get_queue(self) -> List[QueueEntry]:
        """Get all entries from queue"""
        lock = FileLock(self.lock_file, timeout=self.lock_timeout)
        
        try:
            with lock:
                queue_data = self._read_json_file(self.queue_file)
                return [QueueEntry(**entry) for entry in queue_data]
        except (Timeout, Exception):
            return []
    
    def get_completed(self) -> List[QueueEntry]:
        """Get all completed entries"""
        try:
            completed_data = self._read_json_file(self.completed_file)
            return [QueueEntry(**entry) for entry in completed_data]
        except Exception:
            return []
    
    def get_next_pending(self) -> Optional[QueueEntry]:
        """
        Get next pending entry from queue (oldest first)
        
        Returns:
            Next QueueEntry with status 'new', or None
        """
        lock = FileLock(self.lock_file, timeout=self.lock_timeout)
        
        try:
            with lock:
                queue_data = self._read_json_file(self.queue_file)
                
                # Find oldest 'new' entry
                pending = [e for e in queue_data if e.get('status') == 'new']
                if not pending:
                    return None
                
                # Sort by 'added' timestamp
                pending.sort(key=lambda x: x.get('added', ''))
                return QueueEntry(**pending[0])
        
        except (Timeout, Exception):
            return None
    
    def update_status(
        self,
        entry_name: str,
        status: str,
        error: Optional[str] = None
    ) -> bool:
        """
        Update status of an entry
        
        Args:
            entry_name: Name of the entry to update
            status: New status
            error: Optional error message
            
        Returns:
            True if successful
        """
        lock = FileLock(self.lock_file, timeout=self.lock_timeout)
        
        try:
            with lock:
                queue_data = self._read_json_file(self.queue_file)
                
                # Find and update entry
                for entry in queue_data:
                    if entry.get('name') == entry_name:
                        entry['status'] = status
                        entry['last_update'] = datetime.utcnow().isoformat() + 'Z'
                        if error:
                            entry['error'] = error
                        
                        # Move to completed if done
                        if status in ['completed', 'failed']:
                            queue_data.remove(entry)
                            completed_data = self._read_json_file(self.completed_file)
                            completed_data.append(entry)
                            self._write_json_file(self.completed_file, completed_data)
                        
                        self._write_json_file(self.queue_file, queue_data)
                        return True
                
                return False
        
        except (Timeout, Exception):
            return False
