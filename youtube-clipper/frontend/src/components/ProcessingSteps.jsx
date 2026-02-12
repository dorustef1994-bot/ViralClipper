import React from 'react';
import { FaCheck, FaDownload, FaClosedCaptioning, FaChartLine, FaVideo, FaTrophy } from 'react-icons/fa';
import { useApp } from '../contexts/AppContext';

const ProcessingSteps = () => {
  const { status, progress, currentStep, message } = useApp();

  const steps = [
    { key: 'downloading', label: 'Downloading Video', icon: FaDownload },
    { key: 'extracting_captions', label: 'Extracting Captions', icon: FaClosedCaptioning },
    { key: 'detecting_moments', label: 'Finding Viral Moments', icon: FaChartLine },
    { key: 'generating_clips', label: 'Generating Clips', icon: FaVideo },
    { key: 'completed', label: 'Ready!', icon: FaTrophy }
  ];

  const getStepStatus = (stepKey) => {
    const stepIndex = steps.findIndex(s => s.key === stepKey);
    const currentIndex = steps.findIndex(s => s.key === status);
    
    if (stepIndex < currentIndex || status === 'completed') {
      return 'completed';
    } else if (stepIndex === currentIndex) {
      return 'active';
    } else {
      return 'pending';
    }
  };

  if (!status || status === 'pending') {
    return null;
  }

  return (
    <div className="w-full max-w-4xl mx-auto fade-in">
      <div className="bg-gray-800 rounded-lg shadow-xl p-8">
        <h2 className="text-2xl font-bold text-white mb-6 text-center">
          Processing Your Video
        </h2>

        <div className="mb-8">
          <div className="flex justify-between items-center mb-2">
            <span className="text-sm font-medium text-gray-400">{currentStep}</span>
            <span className="text-sm font-medium text-blue-400">{progress}%</span>
          </div>
          <div className="w-full bg-gray-700 rounded-full h-3">
            <div
              className="bg-gradient-to-r from-blue-600 to-purple-600 h-3 rounded-full transition-all duration-500"
              style={{ width: `${progress}%` }}
            ></div>
          </div>
        </div>

        <div className="space-y-4">
          {steps.map((step, index) => {
            const stepStatus = getStepStatus(step.key);
            const Icon = step.icon;

            return (
              <div
                key={step.key}
                className={`flex items-center p-4 rounded-lg transition ${
                  stepStatus === 'completed'
                    ? 'bg-green-900/20 border border-green-600/30'
                    : stepStatus === 'active'
                    ? 'bg-blue-900/20 border border-blue-600/30'
                    : 'bg-gray-700/20 border border-gray-600/30'
                }`}
              >
                <div className="flex-shrink-0 w-10 h-10 flex items-center justify-center rounded-full bg-gray-700">
                  {stepStatus === 'completed' ? (
                    <FaCheck className="text-green-500" />
                  ) : stepStatus === 'active' ? (
                    <div className="spinner"></div>
                  ) : (
                    <Icon className="text-gray-500" />
                  )}
                </div>

                <div className="ml-4 flex-1">
                  <p
                    className={`font-medium ${
                      stepStatus === 'completed'
                        ? 'text-green-400'
                        : stepStatus === 'active'
                        ? 'text-blue-400'
                        : 'text-gray-500'
                    }`}
                  >
                    {step.label}
                  </p>
                  {stepStatus === 'active' && (
                    <p className="text-sm text-gray-400 mt-1">{message}</p>
                  )}
                </div>

                <div className="flex-shrink-0">
                  {stepStatus === 'completed' && (
                    <span className="text-green-500 text-sm font-medium">Done</span>
                  )}
                  {stepStatus === 'active' && (
                    <span className="text-blue-500 text-sm font-medium">In Progress</span>
                  )}
                </div>
              </div>
            );
          })}
        </div>

        {status === 'failed' && (
          <div className="mt-6 p-4 bg-red-900/20 border border-red-600/30 rounded-lg">
            <p className="text-red-400 text-sm">
              <strong>Error:</strong> Processing failed. Please try again with a different video.
            </p>
          </div>
        )}
      </div>
    </div>
  );
};

export default ProcessingSteps;
