import React from 'react';
import { FiAlertCircle, FiX } from 'react-icons/fi';
import './ErrorMessage.css';

const ErrorMessage = ({ message, onClear }) => {
  if (!message) return null;

  return (
    <div className="error-container">
      <div className="error-content">
        <FiAlertCircle className="error-icon" />
        <div className="error-message">
          <h4>Error</h4>
          <p>{message}</p>
        </div>
        {onClear && (
          <button onClick={onClear} className="error-close-btn">
            <FiX />
          </button>
        )}
        </div>
        </div>
  );
};
export default ErrorMessage;
