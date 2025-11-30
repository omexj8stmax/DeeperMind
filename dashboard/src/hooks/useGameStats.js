import { useState, useEffect } from 'react';
import { fetchStatistics } from '../api/client';

export const useGameStats = (pollInterval = 2000) => {
  const [stats, setStats] = useState({
    games_played: 0,
    wins: 0,
    losses: 0,
    win_rate: 0,
    total_profit: 0,
    roi: 0,
    actions: { fold: 0, call: 0, bet: 0 },
    current_strategy: 'Unknown',
  });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchStats = async () => {
      try {
        setLoading(true);
        const data = await fetchStatistics();
        if (data.error) {
          setError(data.error);
        } else {
          setStats(data);
          setError(null);
        }
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchStats();
    const interval = setInterval(fetchStats, pollInterval);

    return () => clearInterval(interval);
  }, [pollInterval]);

  return { stats, loading, error };
};
