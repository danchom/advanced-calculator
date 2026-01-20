import React, { useCallback, useEffect, useState } from 'react';
import { Display } from '../Display/Display';
import { Keypad } from '../Keypad/Keypad';
import { History } from '../History/History';
import { useCalculator } from '../../hooks/useCalculator';
import { useHistory } from '../../hooks/useHistory';
import { ButtonType, HistoryEntry } from '../../types/calculator';
import styles from './Calculator.module.css';

export const Calculator: React.FC = () => {
  const calculator = useCalculator();
  const historyHook = useHistory();
  const [showKeyboardHelp, setShowKeyboardHelp] = useState(false);

  const handleButtonClick = useCallback((value: string, type: ButtonType) => {
    switch (value) {
      case 'clear':
        calculator.clear();
        break;
      case 'clearEntry':
        calculator.clearEntry();
        break;
      case 'backspace':
        calculator.backspace();
        break;
      case 'decimal':
        calculator.inputDecimal();
        break;
      case 'toggleSign':
        calculator.toggleSign();
        break;
      case 'equals':
        calculator.calculate().then(() => {
          // Refresh history after calculation
          historyHook.fetchHistory();
        });
        break;
      default:
        if (type === 'number') {
          calculator.inputNumber(value);
        } else if (type === 'operation') {
          calculator.inputOperation(value);
        } else if (type === 'function') {
          // Handle advanced functions
          const advancedOps = ['sqrt', 'square', 'power', 'sin', 'cos', 'tan', 'log', 'ln', 'inverse', 'percent'];
          if (advancedOps.includes(value)) {
            calculator.calculateAdvanced(value).then(() => {
              historyHook.fetchHistory();
            });
          }
        }
        break;
    }
  }, [calculator, historyHook]);

  const handleHistorySelect = useCallback((entry: HistoryEntry) => {
    // Use the result from history as the current value
    calculator.clear();
    calculator.inputNumber(entry.result.toString());
  }, [calculator]);

  // Keyboard support
  useEffect(() => {
    const handleKeyPress = (event: KeyboardEvent) => {
      const key = event.key;

      // Prevent default for calculator keys
      if ('0123456789+-*/.='.includes(key) || ['Enter', 'Backspace', 'Escape', 'Delete'].includes(key)) {
        event.preventDefault();
      }

      switch (key) {
        case '0': case '1': case '2': case '3': case '4':
        case '5': case '6': case '7': case '8': case '9':
          handleButtonClick(key, 'number');
          break;
        case '+':
          handleButtonClick('add', 'operation');
          break;
        case '-':
          handleButtonClick('subtract', 'operation');
          break;
        case '*':
          handleButtonClick('multiply', 'operation');
          break;
        case '/':
          handleButtonClick('divide', 'operation');
          break;
        case '.':
          handleButtonClick('decimal', 'function');
          break;
        case '=':
        case 'Enter':
          handleButtonClick('equals', 'equals');
          break;
        case 'Backspace':
          handleButtonClick('backspace', 'function');
          break;
        case 'Escape':
        case 'Delete':
          handleButtonClick('clear', 'clear');
          break;
        case 'c':
        case 'C':
          if (event.ctrlKey || event.metaKey) {
            // Don't interfere with copy
            return;
          }
          handleButtonClick('clear', 'clear');
          break;
      }
    };

    window.addEventListener('keydown', handleKeyPress);
    return () => window.removeEventListener('keydown', handleKeyPress);
  }, [handleButtonClick]);

  const keyboardShortcuts = [
    { key: '0-9', action: 'Number input' },
    { key: '+', action: 'Addition' },
    { key: '-', action: 'Subtraction' },
    { key: '*', action: 'Multiplication' },
    { key: '/', action: 'Division' },
    { key: '.', action: 'Decimal point' },
    { key: 'Enter/=', action: 'Calculate' },
    { key: 'Backspace', action: 'Delete last digit' },
    { key: 'Esc/Del', action: 'Clear all' },
    { key: 'C', action: 'Clear all' },
  ];

  return (
    <div className={styles.calculator}>
      <button
        className={styles.helpButton}
        onClick={() => setShowKeyboardHelp(true)}
        title="Keyboard shortcuts"
      >
        ?
      </button>

      <h1 className={styles.title}>Advanced Calculator</h1>

      <div className={styles.layout}>
        <main className={styles.main}>
          <Display state={calculator.state} isLoading={calculator.isLoading} />
          <Keypad
            onButtonClick={handleButtonClick}
            disabled={calculator.isLoading}
          />
        </main>

        <aside className={styles.sidebar}>
          <History
            history={historyHook.history}
            isLoading={historyHook.isLoading}
            onClearHistory={historyHook.clearHistory}
            onSelectEntry={handleHistorySelect}
          />
        </aside>
      </div>

      {/* Keyboard Help Modal */}
      {showKeyboardHelp && (
        <div className={styles.keyboard}>
          <h3 className={styles.keyboardTitle}>Keyboard Shortcuts</h3>
          <ul className={styles.keyboardList}>
            {keyboardShortcuts.map((shortcut, index) => (
              <li key={index} className={styles.keyboardItem}>
                <strong>{shortcut.key}</strong>: {shortcut.action}
              </li>
            ))}
          </ul>
          <button
            className={styles.closeKeyboard}
            onClick={() => setShowKeyboardHelp(false)}
          >
            Close
          </button>
        </div>
      )}
    </div>
  );
};