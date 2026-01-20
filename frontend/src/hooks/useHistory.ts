import { useState, useEffect, useCallback } from 'react';
import { HistoryEntry } from '../types/calculator';
import { calculatorAPI } from '../services/api';

export const useHistory = () => {
  const [history, setHistory] = useState<HistoryEntry[]>([]);
  const [isLoading, setIsLoading] = useState(false);

  const fetchHistory = useCallback(async () => {
    setIsLoading(true);
    try {
      const response = await calculatorAPI.getHistory();
      setHistory(response.history || []);
    } catch (error) {
      console.error('Failed to fetch history:', error);
    } finally {
      setIsLoading(false);
    }
  }, []);

  const clearHistory = useCallback(async () => {
    setIsLoading(true);
    try {
      await calculatorAPI.clearHistory();
      setHistory([]);
    } catch (error) {
      console.error('Failed to clear history:', error);
    } finally {
      setIsLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchHistory();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  return {
    history,
    isLoading,
    fetchHistory,
    clearHistory,
  };
};