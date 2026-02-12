import { useEffect, useRef } from 'react';
import axios from 'axios';
import { useApp } from '../contexts/AppContext';

const API_BASE_URL = '/api';

export const useProcessing = () => {
  const { 
    taskId, 
    status, 
    startProcessing, 
    updateStatus, 
    updateClips 
  } = useApp();
  
  const pollIntervalRef = useRef(null);

  const submitVideo = async (youtubeUrl) => {
    try {
      const response = await axios.post(`${API_BASE_URL}/process`, {
        youtube_url: youtubeUrl
      });
      
      startProcessing(response.data.task_id);
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to submit video');
    }
  };

  const fetchStatus = async (id) => {
    try {
      const response = await axios.get(`${API_BASE_URL}/status/${id}`);
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to fetch status');
    }
  };

  const fetchClips = async (id) => {
    try {
      const response = await axios.get(`${API_BASE_URL}/clips/${id}`);
      return response.data.clips;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to fetch clips');
    }
  };

  useEffect(() => {
    if (taskId && status !== 'completed' && status !== 'failed') {
      pollIntervalRef.current = setInterval(async () => {
        try {
          const statusData = await fetchStatus(taskId);
          updateStatus(statusData);

          if (statusData.status === 'completed') {
            const clipsData = await fetchClips(taskId);
            updateClips(clipsData);
            
            if (pollIntervalRef.current) {
              clearInterval(pollIntervalRef.current);
            }
          } else if (statusData.status === 'failed') {
            if (pollIntervalRef.current) {
              clearInterval(pollIntervalRef.current);
            }
          }
        } catch (error) {
          console.error('Error polling status:', error);
        }
      }, 2000);

      return () => {
        if (pollIntervalRef.current) {
          clearInterval(pollIntervalRef.current);
        }
      };
    }
  }, [taskId, status]);

  return {
    submitVideo,
    fetchStatus,
    fetchClips
  };
};
