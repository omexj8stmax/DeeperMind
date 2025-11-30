import { useState, useEffect } from 'react';
import { fetchCurrentGame } from '../api/client';

export const useCurrentGame = (pollInterval = 1000) => {
  const [gameData, setGameData] = useState({
    equity: 0,
    decision: 'UNKNOWN',
    strategy: 'Unknown',
    call_limit: 0,
    bet_limit: 0,
    outs: 0,
    monte_carlo_progress: 0,
    your_cards: [],
    community_cards: [],
    pot: 0,
    stage: 'Unknown',
    timestamp: new Date().toISOString(),
  });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchGame = async () => {
      try {
        setLoading(true);
        const data = await fetchCurrentGame();
        if (data.error) {
          setError(data.error);
        } else {
          setGameData(data);
          setError(null);
        }
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchGame();
    const interval = setInterval(fetchGame, pollInterval);

    return () => clearInterval(interval);
  }, [pollInterval]);

  return { gameData, loading, error };
};
