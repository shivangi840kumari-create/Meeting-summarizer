import React, { useState } from 'react';
import { ToastContainer, toast } from 'react-toastify';
import 'react-toastify/dist/ReactToastify.css';
import AudioUpload from './components/Upload/AudioUpload';
import SummaryDisplay from './components/Summary/SummaryDisplay';
import LoadingSpinner from './components/Common/LoadingSpinner';
import ErrorMessage from './components/Common/ErrorMessage';
import './App.css';

function App() {
  const [summary, setSummary] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleUploadSuccess = (data) => {
    setSummary(data);
    setError(null);
    toast.success('✅ Meeting processed successfully!');
  };

  const handleUploadError = (errorMsg) => {
    setError(errorMsg);
    setSummary(null);
    toast.error(`❌ ${errorMsg}`);
  };

  const handleClear = () => {
    setSummary(null);
    setError(null);
  };

  return (
    <div className="app-container">
      <div className="app-card">
        <header className="app-header">
          <div className="logo-container">
            <span className="logo-icon">🎙️</span>
            <h1>Meeting Summarizer</h1>
          </div>
          <p className="subtitle">
            Upload your meeting recording and get AI-powered summaries instantly
          </p>
        </header>

        <main className="app-main">
          <AudioUpload 
            onSuccess={handleUploadSuccess}
            onError={handleUploadError}
            setLoading={setLoading}
          />
          
          {loading && <LoadingSpinner />}
          
          {error && <ErrorMessage message={error} onClear={handleClear} />}
          
          {summary && <SummaryDisplay summary={summary} onClear={handleClear} />}
        </main>

        <footer className="app-footer">
          <div className="footer-content">
            <p>Powered by OpenAI Whisper &amp; GPT-4</p>
            <p className="footer-version">v1.0.0</p>
          </div>
        </footer>
      </div>
      <ToastContainer 
        position="bottom-right"
        autoClose={5000}
        hideProgressBar={false}
        newestOnTop={false}
        closeOnClick
        rtl={false}
        pauseOnFocusLoss
        draggable
        pauseOnHover
        theme="light"
      />
    </div>
  );
}

export default App;