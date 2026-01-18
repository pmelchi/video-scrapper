import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { api } from '../services/api';
import { ProgressIndicator } from '../components/ProgressIndicator';
import { AnalysisResult } from '../types';
import './UploadPage.css';

const STEPS = [
  'Upload JSON',
  'Validate JSON',
  'Analyze Content',
  'Select Downloads',
  'Start Downloading',
];

export const UploadPage: React.FC = () => {
  const [currentStep, setCurrentStep] = useState(1);
  const [file, setFile] = useState<File | null>(null);
  const [errors, setErrors] = useState<Array<{ message: string; line?: number }>>([]);
  const [analysisResults, setAnalysisResults] = useState<AnalysisResult[]>([]);
  const [selectedFiles, setSelectedFiles] = useState<Set<number>>(new Set());
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
      setErrors([]);
      setCurrentStep(1);
    }
  };

  const handleUpload = async () => {
    if (!file) return;

    setLoading(true);
    setCurrentStep(2);

    try {
      const response = await api.uploadJSON(file);

      if (!response.success) {
        setErrors(response.errors || []);
        setCurrentStep(2); // Stay on validation step
        return;
      }

      setErrors([]);
      
      if (response.analysis_results && response.analysis_results.length > 0) {
        setAnalysisResults(response.analysis_results);
        setSelectedFiles(new Set(response.analysis_results.map((_, i) => i)));
        setCurrentStep(3);
      } else {
        setCurrentStep(3);
      }
    } catch (error: any) {
      setErrors([{ message: error.response?.data?.detail || 'Upload failed' }]);
      setCurrentStep(2);
    } finally {
      setLoading(false);
    }
  };

  const handleToggleFile = (index: number) => {
    const newSelected = new Set(selectedFiles);
    if (newSelected.has(index)) {
      newSelected.delete(index);
    } else {
      newSelected.add(index);
    }
    setSelectedFiles(newSelected);
  };

  const handleStartDownload = async () => {
    setCurrentStep(5);
    setLoading(true);

    try {
      const entries = Array.from(selectedFiles).map((index) => {
        const result = analysisResults[index];
        return {
          name: result.video_name,
          folder: result.metadata?.folder || 'downloads',
          type: result.download_type,
          status: 'new' as const,
          added: new Date().toISOString(),
          last_update: new Date().toISOString(),
          url: result.url,
        };
      });

      await api.addToQueue(entries);
      navigate('/queue');
    } catch (error: any) {
      alert(`Failed to start download: ${error.response?.data?.detail || 'Unknown error'}`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="upload-page">
      <div className="container">
        <h1>Video & File Downloader</h1>

        <ProgressIndicator
          currentStep={currentStep}
          totalSteps={STEPS.length}
          stepLabels={STEPS}
        />

        {/* Step 1: Upload */}
        {currentStep === 1 && (
          <div className="step-content">
            <div className="upload-area">
              <input
                type="file"
                accept=".json"
                onChange={handleFileChange}
                id="file-input"
                className="file-input"
              />
              <label htmlFor="file-input" className="file-label">
                {file ? file.name : 'Choose JSON File'}
              </label>
              {file && (
                <button onClick={handleUpload} className="btn btn-primary" disabled={loading}>
                  {loading ? 'Processing...' : 'Upload & Validate'}
                </button>
              )}
            </div>
          </div>
        )}

        {/* Step 2: Validation Errors */}
        {currentStep === 2 && errors.length > 0 && (
          <div className="step-content">
            <div className="error-panel">
              <h2>JSON Validation Errors</h2>
              <ul className="error-list">
                {errors.map((error, index) => (
                  <li key={index}>
                    <strong>Line {error.line || 'Unknown'}:</strong> {error.message}
                  </li>
                ))}
              </ul>
              <button onClick={() => setCurrentStep(1)} className="btn btn-secondary">
                Upload Different File
              </button>
            </div>
          </div>
        )}

        {/* Step 3: Analysis Results */}
        {currentStep === 3 && analysisResults.length > 0 && (
          <div className="step-content">
            <h2>Identified Downloads</h2>
            <p>Found {analysisResults.length} downloadable items</p>
            <div className="files-list">
              {analysisResults.map((result, index) => (
                <div key={index} className="file-item">
                  <input
                    type="checkbox"
                    id={`file-${index}`}
                    checked={selectedFiles.has(index)}
                    onChange={() => handleToggleFile(index)}
                  />
                  <label htmlFor={`file-${index}`} className="file-info">
                    <div className="file-name">{result.video_name}</div>
                    <div className="file-type">{result.download_type}</div>
                    <div className="file-url">{result.url}</div>
                  </label>
                </div>
              ))}
            </div>
            <button
              onClick={() => setCurrentStep(4)}
              className="btn btn-primary"
              disabled={selectedFiles.size === 0}
            >
              Continue ({selectedFiles.size} selected)
            </button>
          </div>
        )}

        {/* Step 4: Confirm Selection */}
        {currentStep === 4 && (
          <div className="step-content">
            <h2>Confirm Downloads</h2>
            <p>You have selected {selectedFiles.size} items to download</p>
            <div className="action-buttons">
              <button
                onClick={() => setCurrentStep(3)}
                className="btn btn-secondary"
              >
                Back
              </button>
              <button
                onClick={handleStartDownload}
                className="btn btn-primary"
                disabled={loading}
              >
                {loading ? 'Starting...' : 'Start Downloading'}
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};
