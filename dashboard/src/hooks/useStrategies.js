import { useState, useEffect } from 'react';
import { fetchStrategies } from '../api/client';

export const useStrategies = () => {
  const [strategies, setStrategies] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        setLoading(true);
        const data = await fetchStrategies();
        if (data.error) {
          setError(data.error);
        } else {
          setStrategies(data.strategies || []);
          setError(null);
        }
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  return { strategies, loading, error };
};
