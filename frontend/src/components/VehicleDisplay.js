import React from 'react';
import './VehicleDisplay.css';

function VehicleDisplay({ lastAction }) {
  if (!lastAction) {
    return (
      <div className="vehicle-display">
        <div className="vehicle-placeholder">
          <div className="placeholder-icon">🚗</div>
          <p>Waiting for first vehicle...</p>
        </div>
      </div>
    );
  }

  const vehicleIcons = {
    'Bike': '🏍️',
    'Car': '🚗',
    'Bus': '🚌'
  };

  const actionColors = {
    'Zone A': '#3498db',
    'Zone B': '#2ecc71',
    'Zone C': '#e74c3c',
    'Overflow': '#f39c12',
    'Display FULL': '#95a5a6'
  };

  return (
    <div className="vehicle-display">
      <div className="vehicle-card">
        <div className="vehicle-header">
          <h3>🚦 Current Vehicle</h3>
        </div>
        
        <div className="vehicle-content">
          <div className="vehicle-icon-large">
            {vehicleIcons[lastAction.vehicle_name]}
          </div>
          
          <div className="vehicle-info">
            <div className="info-row">
              <span className="info-label">Type:</span>
              <span className="info-value">{lastAction.vehicle_name}</span>
            </div>
            
            <div className="arrow-container">
              <div className="arrow">→</div>
            </div>
            
            <div className="decision-box" style={{ borderColor: actionColors[lastAction.action_name] }}>
              <div className="decision-label">AI Decision</div>
              <div className="decision-value" style={{ color: actionColors[lastAction.action_name] }}>
                {lastAction.action_name}
              </div>
            </div>
          </div>
          
          <div className="reward-indicator">
            <div className={`reward-badge ${lastAction.reward > 0 ? 'positive' : 'negative'}`}>
              <span className="reward-label">Reward</span>
              <span className="reward-value">
                {lastAction.reward > 0 ? '+' : ''}{lastAction.reward}
              </span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default VehicleDisplay;
