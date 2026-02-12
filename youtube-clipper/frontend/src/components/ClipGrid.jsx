import React from 'react';
import { FaTrophy, FaRedo } from 'react-icons/fa';
import { useApp } from '../contexts/AppContext';
import ClipCard from './ClipCard';

const ClipGrid = () => {
  const { clips, status, taskId, resetApp } = useApp();

  if (status !== 'completed' || clips.length === 0) {
    return null;
  }

  return (
    <div className="w-full max-w-7xl mx-auto fade-in">
      <div className="bg-gray-800 rounded-lg shadow-xl p-8 mb-6">
        <div className="flex items-center justify-center mb-4">
          <FaTrophy className="text-yellow-400 text-4xl mr-3" />
          <h2 className="text-3xl font-bold text-white">
            Your Viral Clips Are Ready!
          </h2>
        </div>
        <p className="text-gray-400 text-center mb-6">
          We generated {clips.length} viral-worthy clips from your video. Preview and download your favorites below.
        </p>
        
        <div className="flex justify-center">
          <button
            onClick={resetApp}
            className="bg-gray-700 hover:bg-gray-600 text-white font-medium py-2 px-6 rounded-lg transition duration-300 flex items-center"
          >
            <FaRedo className="mr-2" />
            Create New Clips
          </button>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {clips.map((clip, index) => (
          <ClipCard key={clip.clip_id} clip={clip} index={index} taskId={taskId} />
        ))}
      </div>

      <div className="mt-8 p-6 bg-gray-800 rounded-lg text-center">
        <p className="text-gray-400 text-sm">
          💡 <strong>Pro Tip:</strong> These clips are optimized for short-form platforms like TikTok, Instagram Reels, and YouTube Shorts!
        </p>
      </div>
    </div>
  );
};

export default ClipGrid;
