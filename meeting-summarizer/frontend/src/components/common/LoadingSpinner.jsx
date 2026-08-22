import React from 'react';
import { ThreeDots } from 'react-loader-spinner';
import './LoadingSpinner.css';

const LoadingSpinner = () => {
  return (
    <div className="spinner-container">
      <div className="spinner-content">
        <ThreeDots
          height="80"
          width="80"
          radius="9"
          color="#667eea"
          ariaLabel="loading"
          visible={true}
        />
        <h3 className="loading-title">Processing your meeting...</h3>
        <p className="loading-subtext">
          This may take a moment. We're transcribing and summarizing your audio.
        </p>
        <div className="loading-steps">
          <div className="step">
            <span className="step-icon">🎙️</span>
            <span>Transcribing audio</span>
          </div>
          <div className="step">
            <span className="step-icon">🤖</span>
            <span>Generating summary</span>
          </div>
          <div className="step">
            <span className="step-icon">📋</span>
            <span>Extracting action items</span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default LoadingSpinner;