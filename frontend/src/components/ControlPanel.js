import React from 'react';
import './ControlPanel.css';

function ControlPanel({ 
  isRunning, 
  currentAgent, 
  speed, 
  onToggleRunning, 
  onReset, 
  onAgentChange, 
  onSpeedChange,
  onStep 
}) {
  const agents = [
    { value: 'q_learning', label: 'Q-Learning', description: 'Tabular off-policy' },
    { value: 'sarsa', label: 'SARSA', description: 'Tabular on-policy' },
    { value: 'dqn', label: 'DQN', description: 'Deep Q-Network' }
  ];

  const speeds = [
    { value: 2000, label: 'Slow', icon: '🐢' },
    { value: 1000, label: 'Normal', icon: '🚶' },
    { value: 500, label: 'Fast', icon: '🏃' },
    { value: 100, label: 'Turbo', icon: '🚀' }
  ];

  return (
    <div className="control-panel">
      <div className="control-section">
        <h3 className="section-title">🎮 Simulation Controls</h3>
        
        <div className="button-group">
          <button 
            className={`control-button ${isRunning ? 'stop' : 'start'}`}
            onClick={onToggleRunning}
          >
            {isRunning ? '⏸️ Pause' : '▶️ Start'}
          </button>
          
          <button 
            className="control-button step"
            onClick={onStep}
            disabled={isRunning}
          >
            ⏭️ Step
          </button>
          
          <button 
            className="control-button reset"
            onClick={onReset}
          >
            🔄 Reset
          </button>
        </div>
      </div>

      <div className="control-section">
        <h3 className="section-title">🤖 Select Algorithm</h3>
        <div className="agent-selector">
          {agents.map(agent => (
            <button
              key={agent.value}
              className={`agent-button ${currentAgent === agent.value ? 'active' : ''}`}
              onClick={() => onAgentChange(agent.value)}
              disabled={isRunning}
            >
              <div className="agent-label">{agent.label}</div>
              <div className="agent-description">{agent.description}</div>
            </button>
          ))}
        </div>
      </div>

      <div className="control-section">
        <h3 className="section-title">⚡ Simulation Speed</h3>
        <div className="speed-selector">
          {speeds.map(s => (
            <button
              key={s.value}
              className={`speed-button ${speed === s.value ? 'active' : ''}`}
              onClick={() => onSpeedChange(s.value)}
            >
              <span className="speed-icon">{s.icon}</span>
              <span className="speed-label">{s.label}</span>
            </button>
          ))}
        </div>
      </div>
    </div>
  );
}

export default ControlPanel;
