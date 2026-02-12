import React, { useState } from 'react';
import { FaYoutube, FaArrowRight } from 'react-icons/fa';
import { useProcessing } from '../hooks/useProcessing';
import { useApp } from '../contexts/AppContext';

const VideoInput = () => {
  const [url, setUrl] = useState('');
  const [isSubmitting, setIsSubmitting] = useState(false);
  const { submitVideo } = useProcessing();
  const { isProcessing } = useApp();

  const exampleUrls = [
    'https://www.youtube.com/watch?v=dQw4w9WgXcQ',
    'https://youtu.be/dQw4w9WgXcQ'
  ];

  const isValidYouTubeUrl = (url) => {
    const patterns = [
      /youtube\.com\/watch\?v=/,
      /youtu\.be\//,
      /youtube\.com\/shorts\//,
      /youtube\.com\/embed\//
    ];
    return patterns.some(pattern => pattern.test(url));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!url.trim()) {
      alert('Please enter a YouTube URL');
      return;
    }

    if (!isValidYouTubeUrl(url)) {
      alert('Please enter a valid YouTube URL');
      return;
    }

    setIsSubmitting(true);

    try {
      await submitVideo(url);
    } catch (error) {
      alert(error.message || 'Failed to submit video');
      setIsSubmitting(false);
    }
  };

  if (isProcessing) {
    return null;
  }

  return (
    <div className="w-full max-w-3xl mx-auto fade-in">
      <div className="bg-gray-800 rounded-lg shadow-xl p-8">
        <div className="flex items-center justify-center mb-6">
          <FaYoutube className="text-red-600 text-5xl mr-3" />
          <h2 className="text-3xl font-bold text-white">Paste YouTube URL</h2>
        </div>

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <input
              type="text"
              value={url}
              onChange={(e) => setUrl(e.target.value)}
              placeholder="https://www.youtube.com/watch?v=..."
              className="w-full px-4 py-3 bg-gray-700 text-white rounded-lg border border-gray-600 focus:border-blue-500 focus:ring-2 focus:ring-blue-500 focus:outline-none transition"
              disabled={isSubmitting}
            />
          </div>

          <button
            type="submit"
            disabled={isSubmitting}
            className="w-full bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700 text-white font-bold py-3 px-6 rounded-lg transition duration-300 flex items-center justify-center disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {isSubmitting ? (
              <>
                <div className="spinner mr-2"></div>
                Processing...
              </>
            ) : (
              <>
                Generate Viral Clips
                <FaArrowRight className="ml-2" />
              </>
            )}
          </button>
        </form>

        <div className="mt-6 pt-6 border-t border-gray-700">
          <p className="text-gray-400 text-sm mb-2">Example URLs:</p>
          <div className="space-y-2">
            {exampleUrls.map((exampleUrl, index) => (
              <button
                key={index}
                onClick={() => setUrl(exampleUrl)}
                className="block w-full text-left px-3 py-2 bg-gray-700 hover:bg-gray-600 text-gray-300 text-sm rounded transition"
              >
                {exampleUrl}
              </button>
            ))}
          </div>
        </div>

        <div className="mt-6 p-4 bg-yellow-900/20 border border-yellow-600/30 rounded-lg">
          <p className="text-yellow-400 text-sm">
            <strong>Note:</strong> This tool is for personal use only. Ensure you have the right to download and use the video content.
          </p>
        </div>
      </div>
    </div>
  );
};

export default VideoInput;
