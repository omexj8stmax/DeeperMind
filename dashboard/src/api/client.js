import axios from 'axios';

const API_BASE_URL = 'http://localhost:8005';

const client = axios.create({
  baseURL: API_BASE_URL,
  timeout: 5000,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const fetchCurrentGame = async () => {
  try {
    const response = await client.get('/api/current-game');
    return response.data;
  } catch (error) {
    console.error('Error fetching current game:', error);
    return { error: error.message };
  }
};

export const fetchStatistics = async () => {
  try {
    const response = await client.get('/api/statistics');
    return response.data;
  } catch (error) {
    console.error('Error fetching statistics:', error);
    return { error: error.message };
  }
};

export const fetchStrategies = async () => {
  try {
    const response = await client.get('/api/strategies');
    return response.data;
  } catch (error) {
    console.error('Error fetching strategies:', error);
    return { strategies: [], error: error.message };
  }
};

export const fetchStrategyDetail = async (strategyName) => {
  try {
    const response = await client.get(`/api/strategy/${strategyName}`);
    return response.data;
  } catch (error) {
    console.error('Error fetching strategy detail:', error);
    return { error: error.message };
  }
};

export const fetchHands = async (page = 1, pageSize = 20) => {
  try {
    const response = await client.get('/api/hands', {
      params: { page, page_size: pageSize },
    });
    return response.data;
  } catch (error) {
    console.error('Error fetching hands:', error);
    return { hands: [], error: error.message };
  }
};

export const fetchHandDetail = async (handId) => {
  try {
    const response = await client.get(`/api/hands/${handId}`);
    return response.data;
  } catch (error) {
    console.error('Error fetching hand detail:', error);
    return { error: error.message };
  }
};

export default client;
