import React, { useCallback, useState } from 'react';
import { useDropzone } from 'react-dropzone';
import { FiUpload, FiFile, FiX } from 'react-icons/fi';
import axios from 'axios';
import './AudioUpload.css';

const AudioUpload = ({ onSuccess, onError, setLoading }) => {
  const [file, setFile] = useState(null);
  const [uploadProgress, setUploadProgress] = useState(0);
  const [isUploading, setIsUploading] = useState(false);

  const onDrop = useCallback((acceptedFiles) => {
    if (acceptedFiles.length > 0) {
      const selectedFile = acceptedFiles[0];
      
      // Validate file size (50MB max)
      if (selectedFile.size > 50 * 1024 * 1024) {
        onError('File size exceeds 50MB limit');
        return;
      }
      
      // Validate file type
      const validTypes = ['audio/mpeg', 'audio/wav', 'audio/m4a', 'audio/webm'];
      const validExtensions = ['.mp3', '.wav', '.m4a', '.webm'];
      const ext = '.' + selectedFile.name.split('.').pop().toLowerCase();
      
      if (!validTypes.includes(selectedFile.type) && !validExtensions.includes(ext)) {
        onError('Invalid file format. Please upload MP3, WAV, M4A, or WEBM');
        return;
      }
      
      setFile(selectedFile);
    }
  }, [onError]);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'audio/mpeg': ['.mp3'],
      'audio/wav': ['.wav'],
      'audio/m4a': ['.m4a'],
      'audio/webm': ['.webm'],
    },
    maxSize: 50 * 1024 * 1024,
    multiple: false,
  });

  const handleUpload = async () => {
    if (!file) return;
    
    setIsUploading(true);
    setLoading(true);
    setUploadProgress(0);
    
    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await axios.post(
        `${import.meta.env.VITE_API_URL}/upload`,
        formData,
        {
          headers: {
            'Content-Type': 'multipart/form-data',
          },
          onUploadProgress: (progressEvent) => {
            const percentCompleted = Math.round(
              (progressEvent.loaded * 100) / progressEvent.total
            );
            setUploadProgress(percentCompleted);
          },
        }
      );
      
      onSuccess(response.data);
      setFile(null);
    } catch (error) {
      const errorMsg = error.response?.data?.detail || 'Upload failed. Please try again.';
      onError(errorMsg);
    } finally {
      setIsUploading(false);
      setLoading(false);
      setUploadProgress(0);
    }
  };

  const handleRemoveFile = () => {
    setFile(null);
    setUploadProgress(0);
  };

  return (
    <div className="upload-container">
      <div 
        {...getRootProps()} 
        className={`dropzone ${isDragActive ? 'active' : ''}`}
      >
        <input {...getInputProps()} />
        <FiUpload className="upload-icon" />
        {isDragActive ? (
          <p>Drop the audio file here...</p>
        ) : (
          <div>
            <p className="drop-text">Drag & drop an audio file here</p>
            <p className="hint-text">or click to browse</p>
            <p className="formats-text">Supported: MP3, WAV, M4A, WEBM (max 50MB)</p>
          </div>
        )}
      </div>

      {file && (
        <div className="file-info">
          <div className="file-details">
            <FiFile className="file-icon" />
            <div className="file-name-container">
              <span className="file-name">{file.name}</span>
              <span className="file-size">
                ({(file.size / (1024 * 1024)).toFixed(2)} MB)
              </span>
            </div>
            <button 
              onClick={handleRemoveFile} 
              className="remove-btn"
              disabled={isUploading}
            >
              <FiX />
            </button>
          </div>
          
          {isUploading && (
            <div className="progress-container">
              <div className="progress-bar">
                <div 
                  className="progress-fill" 
                  style={{ width: `${uploadProgress}%` }}
                />
              </div>
              <span className="progress-text">{uploadProgress}%</span>
            </div>
          )}
          
          <button 
            onClick={handleUpload} 
            disabled={isUploading}
            className="upload-btn"
          >
            {isUploading ? 'Processing...' : 'Upload & Summarize'}
          </button>
        </div>
      )}
    </div>
  );
};

export default AudioUpload;