import React from 'react';
import { AppProvider, useApp } from './contexts/AppContext';
import VideoInput from './components/VideoInput';
import ProcessingSteps from './components/ProcessingSteps';
import ClipGrid from './components/ClipGrid';
import { FaScissors, FaGithub } from 'react-icons/fa';

function AppContent() {
  const { status, error } = useApp();

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 via-gray-800 to-gray-900">
      <div className="container mx-auto px-4 py-8">
        <header className="text-center mb-12">
          <div className="flex items-center justify-center mb-4">
            <FaScissors className="text-blue-500 text-6xl mr-4" />
            <h1 className="text-5xl md:text-6xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-purple-600">
              ViralClip Maker
            </h1>
          </div>
          <p className="text-gray-400 text-lg md:text-xl max-w-2xl mx-auto">
            Transform any YouTube video into viral short clips with AI-powered caption detection and smart moment extraction
          </p>
          <div className="mt-4 flex items-center justify-center space-x-4 text-sm text-gray-500">
            <span className="flex items-center">
              <span className="w-2 h-2 bg-green-500 rounded-full mr-2"></span>
              100% Free
            </span>
            <span className="flex items-center">
              <span className="w-2 h-2 bg-blue-500 rounded-full mr-2"></span>
              Local Processing
            </span>
            <span className="flex items-center">
              <span className="w-2 h-2 bg-purple-500 rounded-full mr-2"></span>
              No Sign-Up Required
            </span>
          </div>
        </header>

        <main className="space-y-8">
          {error && (
            <div className="max-w-3xl mx-auto bg-red-900/20 border border-red-600/30 rounded-lg p-4 fade-in">
              <p className="text-red-400 text-center">
                <strong>Error:</strong> {error}
              </p>
            </div>
          )}

          {!status || status === 'pending' ? (
            <VideoInput />
          ) : status === 'completed' ? (
            <ClipGrid />
          ) : (
            <ProcessingSteps />
          )}
        </main>

        <footer className="mt-16 text-center text-gray-500 text-sm border-t border-gray-800 pt-8">
          <div className="max-w-3xl mx-auto space-y-4">
            <div className="flex items-center justify-center space-x-6">
              <span>Built with React + FastAPI</span>
              <span>•</span>
              <span>Powered by yt-dlp & FFmpeg</span>
              <span>•</span>
              <a 
                href="https://github.com" 
                target="_blank" 
                rel="noopener noreferrer"
                className="hover:text-blue-400 transition flex items-center"
              >
                <FaGithub className="mr-1" />
                Open Source
              </a>
            </div>
            
            <div className="bg-yellow-900/20 border border-yellow-600/30 rounded-lg p-4 text-yellow-400 text-xs">
              <strong>Disclaimer:</strong> This tool is for personal use only. Users are responsible for ensuring they have the right to download and modify video content. 
              Downloading YouTube videos may violate YouTube's Terms of Service. Use at your own risk.
            </div>

            <p className="text-xs">
              Made with ❤️ for content creators | © 2024 ViralClip Maker
            </p>
          </div>
        </footer>
      </div>
    </div>
  );
}

function App() {
  return (
    <AppProvider>
      <AppContent />
    </AppProvider>
  );
}

export default App;
