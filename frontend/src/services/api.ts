/**
 * API service for backend communication
 */
import axios from 'axios';
import {
  JSONUploadResponse,
  QueueEntry,
  QueueStatusResponse
} from '../types';

// Use relative path for proxy (works in both dev via Vite proxy and prod via nginx)
const API_BASE_URL = import.meta.env.VITE_API_URL || '/api/v1';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const api = {
  /**
   * Upload and validate JSON file
   */
  uploadJSON: async (file: File): Promise<JSONUploadResponse> => {
    const formData = new FormData();
    formData.append('file', file);
    
    const response = await apiClient.post<JSONUploadResponse>(
      '/upload',
      formData,
      {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      }
    );
    
    return response.data;
  },

  /**
   * Add entries to download queue
   */
  addToQueue: async (entries: QueueEntry[]): Promise<void> => {
    await apiClient.post('/queue/add', entries);
  },

  /**
   * Get queue status
   */
  getQueueStatus: async (): Promise<QueueStatusResponse> => {
    const response = await apiClient.get<QueueStatusResponse>('/queue/status');
    return response.data;
  },

  /**
   * Get completed downloads
   */
  getCompleted: async (): Promise<QueueEntry[]> => {
    const response = await apiClient.get<{ completed: QueueEntry[] }>('/queue/completed');
    return response.data.completed;
  },

  /**
   * Health check
   */
  healthCheck: async (): Promise<{ status: string }> => {
    const response = await apiClient.get<{ status: string }>('/health');
    return response.data;
  },
};

export default apiClient;
