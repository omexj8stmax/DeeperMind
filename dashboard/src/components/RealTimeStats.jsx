import React from 'react';
import { useGameStats } from '../hooks/useGameStats';
import { PieChart, Pie, Cell, ResponsiveContainer, Legend, Tooltip } from 'recharts';
import styles from './RealTimeStats.module.css';

const RealTimeStats = () => {
  const { stats, loading, error } = useGameStats(2000);

  if (loading && !stats.games_played) {
    return <div className={styles.container}>Loading stats...</div>;
  }

  const actionData = [
    { name: 'Fold', value: stats.actions?.fold || 0 },
    { name: 'Call', value: stats.actions?.call || 0 },
    { name: 'Bet', value: stats.actions?.bet || 0 },
  ];

  const COLORS = ['#ff7300', '#82ca9d', '#ffc658'];

  return (
    <div className={styles.container}>
      <h2>Real-Time Statistics</h2>
      {error && <div className={styles.error}>Error: {error}</div>}

      <div className={styles.statsGrid}>
        <div className={styles.statBox}>
          <div className={styles.label}>Games Played</div>
          <div className={styles.value}>{stats.games_played}</div>
        </div>

        <div className={styles.statBox}>
          <div className={styles.label}>Win Rate</div>
          <div className={styles.value}>{(stats.win_rate * 100).toFixed(1)}%</div>
        </div>

        <div className={styles.statBox}>
          <div className={styles.label}>Total Profit</div>
          <div className={styles.value + ' ' + (stats.total_profit >= 0 ? styles.positive : styles.negative)}>
            ${stats.total_profit.toFixed(2)}
          </div>
        </div>

        <div className={styles.statBox}>
          <div className={styles.label}>ROI</div>
          <div className={styles.value}>{(stats.roi * 100).toFixed(1)}%</div>
        </div>
      </div>

      <div className={styles.chartContainer}>
        <h3>Action Distribution</h3>
        <ResponsiveContainer width="100%" height={250}>
          <PieChart>
            <Pie
              data={actionData}
              cx="50%"
              cy="50%"
              labelLine={false}
              label={({ name, value }) => `${name} ${(value * 100).toFixed(0)}%`}
              outerRadius={80}
              fill="#8884d8"
              dataKey="value"
            >
              {COLORS.map((color, index) => (
                <Cell key={`cell-${index}`} fill={color} />
              ))}
            </Pie>
            <Tooltip formatter={(value) => (value * 100).toFixed(1) + '%'} />
            <Legend />
          </PieChart>
        </ResponsiveContainer>
      </div>

      <div className={styles.strategyInfo}>
        <p>Current Strategy: <strong>{stats.current_strategy}</strong></p>
      </div>
    </div>
  );
};

export default RealTimeStats;
