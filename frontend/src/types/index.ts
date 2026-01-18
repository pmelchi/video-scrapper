/**
 * TypeScript type definitions
 */

export interface QueueEntry {
  name: string;
  folder: string;
  type: 'file' | 'video';
  status: 'new' | 'in-progress' | 'completed' | 'failed';
  added: string;
  last_update: string;
  url: string;
  error?: string;
}

export interface AnalysisResult {
  video_name: string;
  download_type: 'file' | 'video';
  url: string;
  metadata?: Record<string, any>;
}

export interface JSONUploadResponse {
  success: boolean;
  message: string;
  errors?: Array<{
    message: string;
    line?: number;
    column?: number;
    position?: number;
  }>;
  analysis_results?: AnalysisResult[];
}

export interface QueueStatusResponse {
  queue: QueueEntry[];
  completed: QueueEntry[];
  total_pending: number;
  total_completed: number;
  total_failed: number;
}
