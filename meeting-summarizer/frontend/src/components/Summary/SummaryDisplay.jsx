import React from 'react';
import KeyDecisions from './KeyDecisions';
import ActionItems from './ActionItems';
import './SummaryDisplay.css';

const SummaryDisplay = ({ summary, onClear }) => {
  if (!summary) return null;

  return (
    <div className="summary-container">
      <div className="summary-header">
        <h2>📊 Meeting Summary</h2>
        <button onClick={onClear} className="clear-btn" title="Clear summary">
          ✕
        </button>
      </div>

      <div className="short-summary">
        <h3>📝 Quick Overview</h3>
        <p>{summary.short_summary}</p>
      </div>

      <div className="summary-grid">
        <div className="summary-left">
          <KeyDecisions decisions={summary.summary.decisions} />
          <ActionItems items={summary.summary.action_items} />
        </div>
        <div className="summary-right">
          <div className="discussion-points">
            <h3>💬 Key Discussion Points</h3>
            {summary.summary.discussion_points?.length > 0 ? (
              <ul>
                {summary.summary.discussion_points.map((point, index) => (
                  <li key={index}>{point}</li>
                ))}
              </ul>
            ) : (
              <p className="no-items">No discussion points identified</p>
            )}
          </div>
          
          <div className="next-steps">
            <h3>🚀 Next Steps</h3>
            {summary.summary.next_steps?.length > 0 ? (
              <ul>
                {summary.summary.next_steps.map((step, index) => (
                  <li key={index}>{step}</li>
                ))}
              </ul>
            ) : (
              <p className="no-items">No next steps identified</p>
            )}
          </div>
        </div>
      </div>

      <div className="transcript-section">
        <h3>📄 Full Transcript</h3>
        <details>
          <summary className="transcript-toggle">
            <span>Click to expand full transcript</span>
            <span className="toggle-icon">▼</span>
          </summary>
          <div className="transcript-text">
            {summary.transcript}
          </div>
        </details>
      </div>
    </div>
  );
};

export default SummaryDisplay;