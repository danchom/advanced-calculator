import React from 'react';
import { HistoryEntry } from '../../types/calculator';
import styles from './History.module.css';

interface HistoryProps {
  history: HistoryEntry[];
  isLoading: boolean;
  onClearHistory: () => void;
  onSelectEntry?: (entry: HistoryEntry) => void;
}

export const History: React.FC<HistoryProps> = React.memo(({
  history,
  isLoading,
  onClearHistory,
  onSelectEntry,
}) => {
  const formatTimestamp = (timestamp: string) => {
    const date = new Date(timestamp);
    return date.toLocaleTimeString();
  };

  const formatResult = (result: number) => {
    // Format large numbers with exponential notation
    if (Math.abs(result) > 1e15) {
      return result.toExponential(6);
    }

    // Format with appropriate decimal places
    if (result % 1 === 0 && Math.abs(result) < 1e10) {
      return result.toLocaleString();
    }

    return result.toString();
  };

  const handleItemClick = (entry: HistoryEntry) => {
    if (onSelectEntry) {
      onSelectEntry(entry);
    }
  };

  return (
    <div className={styles.history}>
      <div className={styles.header}>
        <h3 className={styles.title}>History</h3>
        <button
          className={styles.clearButton}
          onClick={onClearHistory}
          disabled={isLoading || history.length === 0}
        >
          Clear All
        </button>
      </div>

      {isLoading ? (
        <div className={styles.loading}>Loading history...</div>
      ) : history.length === 0 ? (
        <div className={styles.empty}>No calculations yet</div>
      ) : (
        <ul className={styles.list}>
          {[...history].reverse().map((entry) => (
            <li
              key={entry.id}
              className={styles.item}
              onClick={() => handleItemClick(entry)}
              title="Click to use result"
            >
              <div className={styles.expression}>{entry.expression}</div>
              <div className={styles.result}>= {formatResult(entry.result)}</div>
              <div className={styles.timestamp}>
                {formatTimestamp(entry.timestamp)}
              </div>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
});