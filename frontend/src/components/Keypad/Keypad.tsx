import React, { useState } from 'react';
import { Button } from '../Button/Button';
import { ButtonType } from '../../types/calculator';
import styles from './Keypad.module.css';

interface KeypadProps {
  onButtonClick: (value: string, type: ButtonType) => void;
  disabled?: boolean;
}

export const Keypad: React.FC<KeypadProps> = ({ onButtonClick, disabled = false }) => {
  const [showAdvanced, setShowAdvanced] = useState(false);

  const basicButtons = [
    // Row 1: Clear functions and operations
    { label: 'C', value: 'clear', type: 'clear' as ButtonType },
    { label: 'CE', value: 'clearEntry', type: 'clear' as ButtonType },
    { label: '⌫', value: 'backspace', type: 'function' as ButtonType },
    { label: '÷', value: 'divide', type: 'operation' as ButtonType },

    // Row 2: Numbers and multiply
    { label: '7', value: '7', type: 'number' as ButtonType },
    { label: '8', value: '8', type: 'number' as ButtonType },
    { label: '9', value: '9', type: 'number' as ButtonType },
    { label: '×', value: 'multiply', type: 'operation' as ButtonType },

    // Row 3: Numbers and subtract
    { label: '4', value: '4', type: 'number' as ButtonType },
    { label: '5', value: '5', type: 'number' as ButtonType },
    { label: '6', value: '6', type: 'number' as ButtonType },
    { label: '−', value: 'subtract', type: 'operation' as ButtonType },

    // Row 4: Numbers and add
    { label: '1', value: '1', type: 'number' as ButtonType },
    { label: '2', value: '2', type: 'number' as ButtonType },
    { label: '3', value: '3', type: 'number' as ButtonType },
    { label: '+', value: 'add', type: 'operation' as ButtonType },

    // Row 5: Special functions and equals
    { label: '±', value: 'toggleSign', type: 'function' as ButtonType },
    { label: '0', value: '0', type: 'number' as ButtonType },
    { label: '.', value: 'decimal', type: 'function' as ButtonType },
    { label: '=', value: 'equals', type: 'equals' as ButtonType },
  ];

  const advancedButtons = [
    // Scientific functions
    { label: 'sin', value: 'sin', type: 'function' as ButtonType },
    { label: 'cos', value: 'cos', type: 'function' as ButtonType },
    { label: 'tan', value: 'tan', type: 'function' as ButtonType },
    { label: 'log', value: 'log', type: 'function' as ButtonType },

    { label: '√', value: 'sqrt', type: 'function' as ButtonType },
    { label: 'x²', value: 'square', type: 'function' as ButtonType },
    { label: 'xʸ', value: 'power', type: 'function' as ButtonType },
    { label: 'ln', value: 'ln', type: 'function' as ButtonType },

    { label: '(', value: 'openParen', type: 'function' as ButtonType },
    { label: ')', value: 'closeParen', type: 'function' as ButtonType },
    { label: '%', value: 'percent', type: 'function' as ButtonType },
    { label: '1/x', value: 'inverse', type: 'function' as ButtonType },
  ];

  return (
    <div>
      {/* Advanced Functions Toggle */}
      <button
        className={styles.toggleButton}
        onClick={() => setShowAdvanced(!showAdvanced)}
        disabled={disabled}
      >
        {showAdvanced ? 'Hide Advanced' : 'Show Advanced'} Functions
      </button>

      {/* Advanced Functions Panel */}
      <div className={showAdvanced ? styles.advancedKeypad : styles.hidden}>
        {advancedButtons.map((button, index) => (
          <Button
            key={`advanced-${index}`}
            label={button.label}
            value={button.value}
            type={button.type}
            onClick={onButtonClick}
            disabled={disabled}
          />
        ))}
      </div>

      {/* Basic Calculator Keypad */}
      <div className={styles.keypad}>
        {basicButtons.map((button, index) => (
          <Button
            key={`basic-${index}`}
            label={button.label}
            value={button.value}
            type={button.type}
            onClick={onButtonClick}
            disabled={disabled}
          />
        ))}
      </div>
    </div>
  );
};