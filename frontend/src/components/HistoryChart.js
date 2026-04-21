import React from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import './HistoryChart.css';

function HistoryChart({ history }) {
  if (history.length === 0) {
    return (
      <div className="history-chart">
        <h3 className="chart-title">📊 Real-Time Performance</h3>
        <div className="chart-placeholder">
          <div className="placeholder-icon">📈</div>
          <p>Start simulation to see live data</p>
        </div>
      </div>
    );
  }

  return (
    <div className="history-chart">
      <h3 className="chart-title">📊 Real-Time Performance</h3>
      
      <div className="chart-container">
        <h4 className="subchart-title">Reward Over Time</h4>
        <ResponsiveContainer width="100%" height={200}>
          <LineChart data={history}>
            <CartesianGrid strokeDasharray="3 3" stroke="#ecf0f1" />
            <XAxis 
              dataKey="time" 
              stroke="#7f8c8d"
              label={{ value: 'Time Step', position: 'insideBottom', offset: -5 }}
            />
            <YAxis stroke="#7f8c8d" />
            <Tooltip 
              contentStyle={{ 
                background: 'white', 
                border: '2px solid #667eea',
                borderRadius: '8px'
              }}
            />
            <Line 
              type="monotone" 
              dataKey="reward" 
              stroke="#667eea" 
              strokeWidth={2}
              dot={{ fill: '#667eea', r: 3 }}
              activeDot={{ r: 5 }}
            />
          </LineChart>
        </ResponsiveContainer>
      </div>

      <div className="chart-container">
        <h4 className="subchart-title">Zone Occupancy</h4>
        <ResponsiveContainer width="100%" height={200}>
          <LineChart data={history}>
            <CartesianGrid strokeDasharray="3 3" stroke="#ecf0f1" />
            <XAxis 
              dataKey="time" 
              stroke="#7f8c8d"
              label={{ value: 'Time Step', position: 'insideBottom', offset: -5 }}
            />
            <YAxis stroke="#7f8c8d" />
            <Tooltip 
              contentStyle={{ 
                background: 'white', 
                border: '2px solid #667eea',
                borderRadius: '8px'
              }}
            />
            <Legend />
            <Line 
              type="monotone" 
              dataKey="zone_a" 
              stroke="#3498db" 
              strokeWidth={2}
              name="Zone A (Bikes)"
              dot={false}
            />
            <Line 
              type="monotone" 
              dataKey="zone_b" 
              stroke="#2ecc71" 
              strokeWidth={2}
              name="Zone B (Cars)"
              dot={false}
            />
            <Line 
              type="monotone" 
              dataKey="zone_c" 
              stroke="#e74c3c" 
              strokeWidth={2}
              name="Zone C (Buses)"
              dot={false}
            />
          </LineChart>
        </ResponsiveContainer>
      </div>

      <div className="chart-stats">
        <div className="chart-stat-item">
          <span className="stat-label">Total Steps</span>
          <span className="stat-value">{history.length}</span>
        </div>
        <div className="chart-stat-item">
          <span className="stat-label">Avg Reward</span>
          <span className="stat-value">
            {(history.reduce((sum, h) => sum + h.reward, 0) / history.length).toFixed(1)}
          </span>
        </div>
        <div className="chart-stat-item">
          <span className="stat-label">Max Reward</span>
          <span className="stat-value">
            {Math.max(...history.map(h => h.reward))}
          </span>
        </div>
      </div>
    </div>
  );
}

export default HistoryChart;
