import React, { useState } from 'react';
import { useStrategies } from '../hooks/useStrategies';
import styles from './StrategyComparison.module.css';

const StrategyComparison = () => {
  const { strategies, loading, error } = useStrategies();
  const [sortBy, setSortBy] = useState('win_per_100');
  const [sortOrder, setSortOrder] = useState('desc');

  if (loading) {
    return <div className={styles.container}>Loading strategies...</div>;
  }

  const sortedStrategies = [...strategies].sort((a, b) => {
    const aVal = a[sortBy] || 0;
    const bVal = b[sortBy] || 0;
    return sortOrder === 'desc' ? bVal - aVal : aVal - bVal;
  });

  const handleSort = (column) => {
    if (sortBy === column) {
      setSortOrder(sortOrder === 'desc' ? 'asc' : 'desc');
    } else {
      setSortBy(column);
      setSortOrder('desc');
    }
  };

  return (
    <div className={styles.container}>
      <h2>Strategy Comparison</h2>
      {error && <div className={styles.error}>Error: {error}</div>}

      <div className={styles.tableWrapper}>
        <table className={styles.table}>
          <thead>
            <tr>
              <th onClick={() => handleSort('name')} className={styles.sortable}>
                Strategy Name {sortBy === 'name' && (sortOrder === 'desc' ? '▼' : '▲')}
              </th>
              <th onClick={() => handleSort('games')} className={styles.sortable}>
                Games {sortBy === 'games' && (sortOrder === 'desc' ? '▼' : '▲')}
              </th>
              <th onClick={() => handleSort('win_rate')} className={styles.sortable}>
                Win Rate {sortBy === 'win_rate' && (sortOrder === 'desc' ? '▼' : '▲')}
              </th>
              <th onClick={() => handleSort('profit')} className={styles.sortable}>
                Profit {sortBy === 'profit' && (sortOrder === 'desc' ? '▼' : '▲')}
              </th>
              <th onClick={() => handleSort('roi')} className={styles.sortable}>
                ROI {sortBy === 'roi' && (sortOrder === 'desc' ? '▼' : '▲')}
              </th>
              <th onClick={() => handleSort('win_per_100')} className={styles.sortable}>
                Win/100 {sortBy === 'win_per_100' && (sortOrder === 'desc' ? '▼' : '▲')}
              </th>
            </tr>
          </thead>
          <tbody>
            {sortedStrategies.map((strategy, index) => (
              <tr key={index} className={strategy.profit >= 0 ? styles.positive : styles.negative}>
                <td className={styles.name}>{strategy.name}</td>
                <td>{strategy.games}</td>
                <td>{(strategy.win_rate * 100).toFixed(1)}%</td>
                <td className={strategy.profit >= 0 ? styles.posValue : styles.negValue}>
                  ${strategy.profit.toFixed(2)}
                </td>
                <td>{(strategy.roi * 100).toFixed(2)}%</td>
                <td>{strategy.win_per_100.toFixed(2)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {strategies.length === 0 && !error && (
        <p className={styles.noData}>No strategies data available yet.</p>
      )}
    </div>
  );
};

export default StrategyComparison;
