import React from 'react';

const ActionItems = ({ items }) => {
  if (!items || items.length === 0) {
    return (
      <div className="action-items">
        <h3>📋 Action Items</h3>
        <p className="no-items">No action items identified</p>
      </div>
    );
  }

  return (
    <div className="action-items">
      <h3>📋 Action Items</h3>
      <ul>
        {items.map((item, index) => (
          <li key={index} className="action-item">
            <div className="action-task">{item.task}</div>
            <div className="action-meta">
              {item.assignee && (
                <span className="action-assignee">👤 {item.assignee}</span>
              )}
              {item.deadline && (
                <span className="action-deadline">📅 {item.deadline}</span>
              )}
            </div>
          </li>
        ))}
      </ul>
    </div>
  );
};

export default ActionItems;