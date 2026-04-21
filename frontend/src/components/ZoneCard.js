import React from 'react';
import './ZoneCard.css';

function ZoneCard({ title, icon, current, capacity, percentage, color }) {
  const getStatusColor = () => {
    if (percentage >= 90) return '#e74c3c';
    if (percentage >= 70) return '#f39c12';
    return '#2ecc71';
  };

  return (
    <div className="zone-card" style={{ borderTopColor: color }}>
      <div className="zone-header">
        <span className="zone-icon">{icon}</span>
        <h3 className="zone-title">{title}</h3>
      </div>
      
      <div className="zone-stats">
        <div className="zone-count">
          <span className="current">{current}</span>
          <span className="separator">/</span>
          <span className="capacity">{capacity}</span>
        </div>
        
        <div className="zone-percentage" style={{ color: getStatusColor() }}>
          {percentage.toFixed(1)}%
        </div>
      </div>

      <div className="progress-bar">
        <div 
          className="progress-fill" 
          style={{ 
            width: `${Math.min(percentage, 100)}%`,
            backgroundColor: getStatusColor()
          }}
        />
      </div>

      <div className="zone-status">
        {percentage >= 90 ? (
          <span className="status-badge full">🔴 FULL</span>
        ) : percentage >= 70 ? (
          <span className="status-badge warning">🟡 FILLING UP</span>
        ) : (
          <span className="status-badge available">🟢 AVAILABLE</span>
        )}
      </div>
    </div>
  );
}

export default ZoneCard;
