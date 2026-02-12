import React, { createContext, useContext, useState } from 'react';

const AppContext = createContext();

export const useApp = () => {
  const context = useContext(AppContext);
  if (!context) {
    throw new Error('useApp must be used within AppProvider');
  }
  return context;
};

export const AppProvider = ({ children }) => {
  const [taskId, setTaskId] = useState(null);
  const [status, setStatus] = useState(null);
  const [progress, setProgress] = useState(0);
  const [currentStep, setCurrentStep] = useState('');
  const [message, setMessage] = useState('');
  const [clips, setClips] = useState([]);
  const [error, setError] = useState(null);
  const [isProcessing, setIsProcessing] = useState(false);

  const startProcessing = (newTaskId) => {
    setTaskId(newTaskId);
    setIsProcessing(true);
    setStatus('pending');
    setProgress(0);
    setError(null);
    setClips([]);
  };

  const updateStatus = (statusData) => {
    setStatus(statusData.status);
    setProgress(statusData.progress);
    setCurrentStep(statusData.current_step);
    setMessage(statusData.message);
    if (statusData.error) {
      setError(statusData.error);
    }
  };

  const updateClips = (clipsData) => {
    setClips(clipsData);
  };

  const resetApp = () => {
    setTaskId(null);
    setStatus(null);
    setProgress(0);
    setCurrentStep('');
    setMessage('');
    setClips([]);
    setError(null);
    setIsProcessing(false);
  };

  const value = {
    taskId,
    status,
    progress,
    currentStep,
    message,
    clips,
    error,
    isProcessing,
    startProcessing,
    updateStatus,
    updateClips,
    resetApp,
  };

  return <AppContext.Provider value={value}>{children}</AppContext.Provider>;
};
