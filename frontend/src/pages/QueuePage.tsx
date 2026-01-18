import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { api } from '../services/api';
import { QueueEntry } from '../types';
import './QueuePage.css';

export const QueuePage: React.FC = () => {
  const [queue, setQueue] = useState<QueueEntry[]>([]);
  const [completed, setCompleted] = useState<QueueEntry[]>([]);
  const [stats, setStats] = useState({
    total_pending: 0,
    total_completed: 0,
    total_failed: 0,
  });
  const [loading, setLoading] = useState(true);
  const [showCompleted, setShowCompleted] = useState(false);

  const fetchQueueStatus = async () => {
    try {
      const response = await api.getQueueStatus();
      setQueue(response.queue);
      setStats({
        total_pending: response.total_pending,
        total_completed: response.total_completed,
        total_failed: response.total_failed,
      });
    } catch (error) {
      console.error('Failed to fetch queue status:', error);
    } finally {
      setLoading(false);
    }
  };

  const fetchCompleted = async () => {
    try {
      const completedList = await api.getCompleted();
      setCompleted(completedList);
    } catch (error) {
      console.error('Failed to fetch completed:', error);
    }
  };

  useEffect(() => {
    fetchQueueStatus();
    const interval = setInterval(fetchQueueStatus, 5000); // Poll every 5 seconds
    return () => clearInterval(interval);
  }, []);

  useEffect(() => {
    if (showCompleted) {
      fetchCompleted();
    }
  }, [showCompleted]);

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'completed':
        return '#4caf50';
      case 'failed':
        return '#f44336';
      case 'in-progress':
        return '#ff9800';
      default:
        return '#2196f3';
    }
  };

  return (
    <div className="queue-page">
      <div className="container">
        <div className="header">
          <h1>Download Queue</h1>
          <Link to="/" className="btn btn-secondary">
            Upload New File
          </Link>
        </div>

        {loading ? (
          <div className="loading">Loading...</div>
        ) : (
          <>
            <div className="stats">
              <div className="stat-item">
                <div className="stat-value">{stats.total_pending}</div>
                <div className="stat-label">Pending</div>
              </div>
              <div className="stat-item">
                <div className="stat-value" style={{ color: '#4caf50' }}>
                  {stats.total_completed}
                </div>
                <div className="stat-label">Completed</div>
              </div>
              <div className="stat-item">
                <div className="stat-value" style={{ color: '#f44336' }}>
                  {stats.total_failed}
                </div>
                <div className="stat-label">Failed</div>
              </div>
            </div>

            <div className="queue-section">
              <h2>Current Queue</h2>
              {queue.length === 0 ? (
                <div className="empty-state">No items in queue</div>
              ) : (
                <div className="queue-list">
                  {queue.map((entry, index) => (
                    <div key={index} className="queue-item">
                      <div className="queue-item-header">
                        <span className="queue-item-name">{entry.name}</span>
                        <span
                          className="queue-item-status"
                          style={{ color: getStatusColor(entry.status) }}
                        >
                          {entry.status}
                        </span>
                      </div>
                      <div className="queue-item-details">
                        <div>Type: {entry.type}</div>
                        <div>Folder: {entry.folder}</div>
                        <div>Added: {new Date(entry.added).toLocaleString()}</div>
                        {entry.error && (
                          <div className="error-message">Error: {entry.error}</div>
                        )}
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>

            <div className="completed-section">
              <button
                onClick={() => setShowCompleted(!showCompleted)}
                className="btn btn-secondary"
              >
                {showCompleted ? 'Hide' : 'Show'} Completed Downloads
              </button>

              {showCompleted && (
                <div className="completed-list">
                  <h3>Previously Downloaded (sorted by last update)</h3>
                  {completed.length === 0 ? (
                    <div className="empty-state">No completed downloads</div>
                  ) : (
                    completed.map((entry, index) => (
                      <div key={index} className="completed-item">
                        <div className="completed-item-header">
                          <span className="completed-item-name">{entry.name}</span>
                          <span
                            className="completed-item-status"
                            style={{ color: getStatusColor(entry.status) }}
                          >
                            {entry.status}
                          </span>
                        </div>
                        <div className="completed-item-details">
                          <div>Type: {entry.type}</div>
                          <div>Last Updated: {new Date(entry.last_update).toLocaleString()}</div>
                          {entry.error && (
                            <div className="error-message">Error: {entry.error}</div>
                          )}
                        </div>
                      </div>
                    ))
                  )}
                </div>
              )}
            </div>
          </>
        )}
      </div>
    </div>
  );
};
