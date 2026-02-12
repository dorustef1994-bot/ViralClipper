import React, { useState } from 'react';
import { FaDownload, FaClock, FaStar } from 'react-icons/fa';

const ClipCard = ({ clip, index, taskId }) => {
  const [isDownloading, setIsDownloading] = useState(false);

  const handleDownload = async () => {
    setIsDownloading(true);
    try {
      const response = await fetch(`/api/download/${taskId}/${clip.clip_id}`);
      const blob = await response.blob();
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `viral_clip_${index + 1}.mp4`;
      document.body.appendChild(a);
      a.click();
      window.URL.revokeObjectURL(url);
      document.body.removeChild(a);
    } catch (error) {
      console.error('Download error:', error);
      alert('Failed to download clip');
    } finally {
      setIsDownloading(false);
    }
  };

  const formatDuration = (seconds) => {
    const mins = Math.floor(seconds / 60);
    const secs = Math.floor(seconds % 60);
    return `${mins}:${secs.toString().padStart(2, '0')}`;
  };

  const getScoreStars = (score) => {
    const stars = Math.min(5, Math.max(1, Math.ceil(score / 10)));
    return stars;
  };

  return (
    <div className="bg-gray-800 rounded-lg overflow-hidden shadow-lg hover:shadow-2xl transition-all duration-300 transform hover:scale-105">
      <div className="relative">
        <video
          controls
          preload="metadata"
          className="w-full h-48 object-cover bg-black"
          src={clip.file_url}
        >
          Your browser does not support the video tag.
        </video>
        <div className="absolute top-2 right-2 bg-black/70 px-2 py-1 rounded flex items-center">
          <FaClock className="text-white text-xs mr-1" />
          <span className="text-white text-xs font-medium">
            {formatDuration(clip.duration)}
          </span>
        </div>
      </div>

      <div className="p-4">
        <div className="flex items-center justify-between mb-2">
          <h3 className="text-lg font-bold text-white">Clip {index + 1}</h3>
          <div className="flex items-center">
            {[...Array(getScoreStars(clip.score))].map((_, i) => (
              <FaStar key={i} className="text-yellow-400 text-sm" />
            ))}
          </div>
        </div>

        <p className="text-gray-400 text-sm mb-3 line-clamp-2">
          {clip.caption_snippet}
        </p>

        <div className="flex items-center justify-between text-xs text-gray-500 mb-3">
          <span>Start: {formatDuration(clip.start_time)}</span>
          <span>End: {formatDuration(clip.end_time)}</span>
        </div>

        <button
          onClick={handleDownload}
          disabled={isDownloading}
          className="w-full bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700 text-white font-medium py-2 px-4 rounded-lg transition duration-300 flex items-center justify-center disabled:opacity-50"
        >
          {isDownloading ? (
            <>
              <div className="spinner mr-2"></div>
              Downloading...
            </>
          ) : (
            <>
              <FaDownload className="mr-2" />
              Download Clip
            </>
          )}
        </button>
      </div>
    </div>
  );
};

export default ClipCard;
