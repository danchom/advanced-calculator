import React from 'react';
import { CalculatorState } from '../../types/calculator';
import styles from './Display.module.css';

interface DisplayProps {
  state: CalculatorState;
  isLoading: boolean;
}

export const Display: React.FC<DisplayProps> = React.memo(({ state, isLoading }) => {
  const formatNumber = (num: string) => {
    // Handle error states
    if (state.isError) return num;

    // Handle loading state
    if (isLoading) return 'Calculating...';

    // Parse and format the number
    const parsed = parseFloat(num);
    if (isNaN(parsed)) return '0';

    // Format large numbers with exponential notation
    if (Math.abs(parsed) > 1e15) {
      return parsed.toExponential(6);
    }

    // Format with appropriate decimal places
    if (parsed % 1 === 0 && Math.abs(parsed) < 1e10) {
      // Integer display
      return parsed.toLocaleString();
    } else {
      // Decimal display - limit to reasonable precision
      return parsed.toString();
    }
  };

  const getOperationDisplay = () => {
    if (state.operation && state.previousValue !== null) {
      const opSymbol = {
        add: '+',
        subtract: '−',
        multiply: '×',
        divide: '÷',
      }[state.operation] || state.operation;

      return `${state.previousValue} ${opSymbol}`;
    }
    return '';
  };

  const displayClasses = [
    styles.display,
    state.isError ? styles.error : '',
    isLoading ? styles.loading : '',
  ].filter(Boolean).join(' ');

  return (
    <div className={displayClasses}>
      <div style={{ width: '100%' }}>
        {getOperationDisplay() && (
          <div className={styles.operation}>
            {getOperationDisplay()}
          </div>
        )}
        <div className={styles.value}>
          {formatNumber(state.display)}
        </div>
      </div>
    </div>
  );
});