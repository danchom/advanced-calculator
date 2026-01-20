export interface CalculationRequest {
  operation: string;
  num1: number;
  num2: number;
}

export interface AdvancedCalculationRequest {
  operation: string;
  num1: number;
  num2?: number;
}

export interface CalculationResult {
  result?: number;
  expression?: string;
  error?: string;
}

export interface HistoryEntry {
  id: string;
  operation: string;
  operands: number[];
  result: number;
  timestamp: string;
  expression: string;
}

export interface HistoryResponse {
  history: HistoryEntry[];
}

export type ButtonType = 'number' | 'operation' | 'function' | 'clear' | 'equals';

export interface ButtonConfig {
  label: string;
  value: string;
  type: ButtonType;
  className?: string;
}

export interface CalculatorState {
  display: string;
  currentValue: number;
  previousValue: number | null;
  operation: string | null;
  isResult: boolean;
  isError: boolean;
}