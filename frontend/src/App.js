import React, { useState, useEffect } from 'react';
import './App.css';
import Dashboard from './pages/Dashboard';
import api from './services/api';

function App() {
  const [initialized, setInitialized] = useState(false);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    initializeApp();
  }, []);

  const initializeApp = async () => {
    try {
      setLoading(true);
      await api.initialize('dqn');
      setInitialized(true);
      setError(null);
    } catch (err) {
      setError('Failed to connect to backend. Make sure the API is running on http://localhost:5000');
      console.error('Initialization error:', err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="loading-container">
        <div className="loading-spinner"></div>
        <h2>Initializing Smart Parking System...</h2>
        <p>Loading RL agents and environment</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="error-container">
        <div className="error-box">
          <h2>⚠️ Connection Error</h2>
          <p>{error}</p>
          <button onClick={initializeApp} className="retry-button">
            Retry Connection
          </button>
          <div className="error-help">
            <h3>Quick Start:</h3>
            <ol>
              <li>Navigate to backend folder: <code>cd backend</code></li>
              <li>Install dependencies: <code>pip install -r requirements.txt</code></li>
              <li>Run API: <code>python api/app.py</code></li>
            </ol>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="App">
      <Dashboard />
    </div>
  );
}

export default App;
