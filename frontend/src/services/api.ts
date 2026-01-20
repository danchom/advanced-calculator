import axios from 'axios';
import { CalculationRequest, AdvancedCalculationRequest, CalculationResult, HistoryResponse } from '../types/calculator';

const API_BASE_URL = 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const calculatorAPI = {
  // Basic calculations
  calculate: async (request: CalculationRequest): Promise<CalculationResult> => {
    try {
      const response = await api.post('/calculate', request);
      return response.data;
    } catch (error) {
      console.error('Calculation error:', error);
      return { error: 'Network error occurred' };
    }
  },

  // Advanced calculations
  calculateAdvanced: async (request: AdvancedCalculationRequest): Promise<CalculationResult> => {
    try {
      const response = await api.post('/calculate/advanced', request);
      return response.data;
    } catch (error) {
      console.error('Advanced calculation error:', error);
      return { error: 'Network error occurred' };
    }
  },

  // Get calculation history
  getHistory: async (): Promise<HistoryResponse> => {
    try {
      const response = await api.get('/history');
      return response.data;
    } catch (error) {
      console.error('History fetch error:', error);
      return { history: [] };
    }
  },

  // Clear calculation history
  clearHistory: async (): Promise<void> => {
    try {
      await api.delete('/history');
    } catch (error) {
      console.error('History clear error:', error);
    }
  },

  // Fibonacci calculation
  fibonacci: async (n: number): Promise<CalculationResult> => {
    try {
      const response = await api.post('/fibonacci', { n });
      return response.data;
    } catch (error) {
      console.error('Fibonacci calculation error:', error);
      return { error: 'Network error occurred' };
    }
  },
};