import React from 'react';
import './StatsPanel.css';

function StatsPanel({ stats, lastAction }) {
  const successRate = stats.total_vehicles > 0 
    ? ((stats.successful_parkings / stats.total_vehicles) * 100).toFixed(1)
    : 0;

  const statItems = [
    { label: 'Total Vehicles', value: stats.total_vehicles, icon: '🚗', color: '#3498db' },
    { label: 'Successful Parkings', value: stats.successful_parkings, icon: '✅', color: '#2ecc71' },
    { label: 'Wrong Assignments', value: stats.wrong_assignments, icon: '❌', color: '#e74c3c' },
    { label: 'Overflow Redirects', value: stats.overflow_count, icon: '↗️', color: '#f39c12' },
    { label: 'Success Rate', value: `${successRate}%`, icon: '📊', color: '#9b59b6' },
    { label: 'Time Step', value: `${stats.time_step}/90`, icon: '⏱️', color: '#34495e' },
  ];

  return (
    <div className="stats-panel">
      <h3 className="stats-title">📈 Performance Metrics</h3>
      
      <div className="stats-grid">
        {statItems.map((item, index) => (
          <div key={index} className="stat-item" style={{ borderLeftColor: item.color }}>
            <div className="stat-icon">{item.icon}</div>
            <div className="stat-content">
              <div className="stat-label">{item.label}</div>
              <div className="stat-value" style={{ color: item.color }}>
                {item.value}
              </div>
            </div>
          </div>
        ))}
      </div>

      {lastAction && (
        <div className="last-action">
          <h4 className="action-title">🎯 Last Action</h4>
          <div className="action-details">
            <div className="action-row">
              <span className="action-label">Vehicle:</span>
              <span className="action-value">{lastAction.vehicle_name}</span>
            </div>
            <div className="action-row">
              <span className="action-label">Decision:</span>
              <span className="action-value">{lastAction.action_name}</span>
            </div>
            <div className="action-row">
              <span className="action-label">Reward:</span>
              <span 
                className={`action-value ${lastAction.reward > 0 ? 'positive' : 'negative'}`}
              >
                {lastAction.reward > 0 ? '+' : ''}{lastAction.reward}
              </span>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default StatsPanel;
