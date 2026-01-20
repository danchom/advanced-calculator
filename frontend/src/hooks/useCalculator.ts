import { useState, useCallback } from 'react';
import { CalculatorState } from '../types/calculator';
import { calculatorAPI } from '../services/api';

const initialState: CalculatorState = {
  display: '0',
  currentValue: 0,
  previousValue: null,
  operation: null,
  isResult: false,
  isError: false,
};

export const useCalculator = () => {
  const [state, setState] = useState<CalculatorState>(initialState);
  const [isLoading, setIsLoading] = useState(false);

  const clear = useCallback(() => {
    setState(initialState);
  }, []);

  const clearEntry = useCallback(() => {
    setState(prev => ({
      ...prev,
      display: '0',
      currentValue: 0,
      isError: false,
    }));
  }, []);

  const inputNumber = useCallback((num: string) => {
    setState(prev => {
      if (prev.isError) {
        return {
          ...initialState,
          display: num,
          currentValue: parseFloat(num),
        };
      }

      if (prev.isResult) {
        return {
          ...prev,
          display: num,
          currentValue: parseFloat(num),
          isResult: false,
        };
      }

      // If an operation was just selected, start fresh with the new number
      if (prev.operation && prev.previousValue !== null && prev.display === prev.previousValue.toString()) {
        return {
          ...prev,
          display: num,
          currentValue: parseFloat(num),
        };
      }

      const newDisplay = prev.display === '0' ? num : prev.display + num;
      return {
        ...prev,
        display: newDisplay,
        currentValue: parseFloat(newDisplay),
      };
    });
  }, []);

  const inputDecimal = useCallback(() => {
    setState(prev => {
      if (prev.isError || prev.isResult) {
        return {
          ...prev,
          display: '0.',
          currentValue: 0,
          isResult: false,
          isError: false,
        };
      }

      if (prev.display.includes('.')) {
        return prev;
      }

      const newDisplay = prev.display + '.';
      return {
        ...prev,
        display: newDisplay,
      };
    });
  }, []);

  const inputOperation = useCallback((op: string) => {
    setState(prev => {
      if (prev.isError) {
        return prev;
      }

      return {
        ...prev,
        operation: op,
        previousValue: prev.currentValue,
        display: prev.currentValue.toString(),
        isResult: false,
      };
    });
  }, []);

  const calculate = useCallback(async () => {
    if (state.operation && state.previousValue !== null) {
      setIsLoading(true);

      try {
        const result = await calculatorAPI.calculate({
          operation: state.operation,
          num1: state.previousValue,
          num2: state.currentValue,
        });

        if (result.error) {
          setState(prev => ({
            ...prev,
            display: result.error,
            isError: true,
            operation: null,
            previousValue: null,
          }));
        } else if (result.result !== undefined) {
          setState(prev => ({
            ...prev,
            display: result.result!.toString(),
            currentValue: result.result!,
            operation: null,
            previousValue: null,
            isResult: true,
          }));
        }
      } catch (error) {
        setState(prev => ({
          ...prev,
          display: 'Network Error',
          isError: true,
          operation: null,
          previousValue: null,
        }));
      } finally {
        setIsLoading(false);
      }
    }
  }, [state.operation, state.previousValue, state.currentValue]);

  const calculateAdvanced = useCallback(async (operation: string) => {
    setIsLoading(true);

    try {
      const result = await calculatorAPI.calculateAdvanced({
        operation,
        num1: state.currentValue,
      });

      if (result.error) {
        setState(prev => ({
          ...prev,
          display: result.error,
          isError: true,
        }));
      } else if (result.result !== undefined) {
        setState(prev => ({
          ...prev,
          display: result.result!.toString(),
          currentValue: result.result!,
          isResult: true,
        }));
      }
    } catch (error) {
      setState(prev => ({
        ...prev,
        display: 'Network Error',
        isError: true,
      }));
    } finally {
      setIsLoading(false);
    }
  }, [state.currentValue]);

  const toggleSign = useCallback(() => {
    setState(prev => {
      if (prev.isError) return prev;

      const newValue = -prev.currentValue;
      return {
        ...prev,
        display: newValue.toString(),
        currentValue: newValue,
      };
    });
  }, []);

  const backspace = useCallback(() => {
    setState(prev => {
      if (prev.isError || prev.isResult) {
        return initialState;
      }

      if (prev.display.length <= 1) {
        return {
          ...prev,
          display: '0',
          currentValue: 0,
        };
      }

      const newDisplay = prev.display.slice(0, -1);
      return {
        ...prev,
        display: newDisplay,
        currentValue: parseFloat(newDisplay) || 0,
      };
    });
  }, []);

  return {
    state,
    isLoading,
    clear,
    clearEntry,
    inputNumber,
    inputDecimal,
    inputOperation,
    calculate,
    calculateAdvanced,
    toggleSign,
    backspace,
  };
};