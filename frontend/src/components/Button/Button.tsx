import React from 'react';
import { ButtonType } from '../../types/calculator';
import styles from './Button.module.css';

interface ButtonProps {
  label: string;
  value: string;
  type: ButtonType;
  onClick: (value: string, type: ButtonType) => void;
  disabled?: boolean;
  className?: string;
}

export const Button: React.FC<ButtonProps> = ({
  label,
  value,
  type,
  onClick,
  disabled = false,
  className = '',
}) => {
  const handleClick = () => {
    if (!disabled) {
      onClick(value, type);
    }
  };

  const buttonClasses = [
    styles.button,
    styles[type],
    className,
  ].filter(Boolean).join(' ');

  return (
    <button
      className={buttonClasses}
      onClick={handleClick}
      disabled={disabled}
      aria-label={`${type} button: ${label}`}
    >
      {label}
    </button>
  );
};