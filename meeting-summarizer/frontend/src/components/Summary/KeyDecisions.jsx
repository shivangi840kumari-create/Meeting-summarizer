import React from 'react';

const KeyDecisions = ({ decisions }) => {
  if (!decisions || decisions.length === 0) {
    return (
      <div className="key-decisions">
        <h3>✅ Key Decisions</h3>
        <p className="no-items">No key decisions identified</p>
      </div>
    );
  }

  return (
    <div className="key-decisions">
      <h3>✅ Key Decisions</h3>
      <ul>
        {decisions.map((decision, index) => (
          <li key={index}>{decision}</li>
        ))}
      </ul>
    </div>
  );
};

export default KeyDecisions;