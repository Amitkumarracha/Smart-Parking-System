import React, { useState, useEffect } from 'react';
import './Dashboard.css';
import api from '../services/api';
import ZoneCard from '../components/ZoneCard';
import ControlPanel from '../components/ControlPanel';
import StatsPanel from '../components/StatsPanel';
import HistoryChart from '../components/HistoryChart';
import VehicleDisplay from '../components/VehicleDisplay';

function Dashboard() {
  const [stats, setStats] = useState(null);
  const [currentAgent, setCurrentAgent] = useState('dqn');
  const [isRunning, setIsRunning] = useState(false);
  const [history, setHistory] = useState([]);
  const [lastAction, setLastAction] = useState(null);
  const [speed, setSpeed] = useState(1000);

  useEffect(() => {
    loadStats();
  }, []);

  useEffect(() => {
    let interval;
    if (isRunning) {
      interval = setInterval(() => {
        takeStep();
      }, speed);
    }
    return () => clearInterval(interval);
  }, [isRunning, speed]);

  const loadStats = async () => {
    try {
      const data = await api.getStats();
      setStats(data);
    } catch (error) {
      console.error('Error loading stats:', error);
    }
  };

  const takeStep = async () => {
    try {
      const result = await api.step();
      setLastAction(result);
      await loadStats();
      
      setHistory(prev => [...prev, {
        time: result.time_step,
        reward: result.reward,
        zone_a: result.zone_a,
        zone_b: result.zone_b,
        zone_c: result.zone_c,
      }].slice(-50)); // Keep last 50 steps

      if (result.done) {
        setIsRunning(false);
      }
    } catch (error) {
      console.error('Error taking step:', error);
      setIsRunning(false);
    }
  };

  const handleReset = async () => {
    try {
      setIsRunning(false);
      await api.reset();
      await loadStats();
      setHistory([]);
      setLastAction(null);
    } catch (error) {
      console.error('Error resetting:', error);
    }
  };

  const handleAgentChange = async (agent) => {
    try {
      setIsRunning(false);
      await api.switchAgent(agent);
      setCurrentAgent(agent);
      await handleReset();
    } catch (error) {
      console.error('Error switching agent:', error);
    }
  };

  const toggleRunning = () => {
    setIsRunning(!isRunning);
  };

  if (!stats) {
    return <div className="dashboard-loading">Loading dashboard...</div>;
  }

  return (
    <div className="dashboard">
      <header className="dashboard-header">
        <div className="header-content">
          <h1>🚗 Smart College Parking System</h1>
          <p>Reinforcement Learning in Action</p>
        </div>
        <div className="header-badge">
          <span className="agent-badge">{currentAgent.toUpperCase()}</span>
        </div>
      </header>

      <div className="dashboard-content">
        <div className="main-section">
          <div className="zones-container">
            <ZoneCard
              title="Zone A - Bikes"
              icon="🏍️"
              current={stats.zone_a}
              capacity={stats.zone_a_capacity}
              percentage={stats.zone_a_percentage}
              color="#3498db"
            />
            <ZoneCard
              title="Zone B - Cars"
              icon="🚗"
              current={stats.zone_b}
              capacity={stats.zone_b_capacity}
              percentage={stats.zone_b_percentage}
              color="#2ecc71"
            />
            <ZoneCard
              title="Zone C - Buses"
              icon="🚌"
              current={stats.zone_c}
              capacity={stats.zone_c_capacity}
              percentage={stats.zone_c_percentage}
              color="#e74c3c"
            />
          </div>

          <VehicleDisplay lastAction={lastAction} />

          <ControlPanel
            isRunning={isRunning}
            currentAgent={currentAgent}
            speed={speed}
            onToggleRunning={toggleRunning}
            onReset={handleReset}
            onAgentChange={handleAgentChange}
            onSpeedChange={setSpeed}
            onStep={takeStep}
          />

          <StatsPanel stats={stats} lastAction={lastAction} />
        </div>

        <div className="side-section">
          <HistoryChart history={history} />
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
