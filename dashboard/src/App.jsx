import React from 'react';
import RealTimeStats from './components/RealTimeStats';
import StrategyComparison from './components/StrategyComparison';
import './App.css';

function App() {
  return (
    <div className="app">
      <header className="header">
        <h1>🎰 Poker Bot Dashboard</h1>
        <p className="subtitle">Real-time monitoring and strategy analysis</p>
      </header>

      <main className="main-content">
        <RealTimeStats />
        <StrategyComparison />
      </main>

      <footer className="footer">
        <p>Bot API: http://localhost:8005 | Dashboard: Real-time Updates Enabled</p>
      </footer>
    </div>
  );
}

export default App;
