'use client';

import { useState, useEffect, useCallback } from 'react';
import { api } from './api';
import { MatchScore } from '../types';

export function useJobScore(jobId: string | null) {
  const [score, setScore] = useState<MatchScore | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const fetchScore = useCallback(async () => {
    if (!jobId) return;
    setLoading(true);
    setError(null);
    try {
      const data = await api.getJobScore(jobId);
      setScore(data);
    } catch {
      // If not cached yet, trigger scoring on demand
      try {
        const data = await api.scoreJob(jobId);
        setScore(data);
      } catch (err: any) {
        setError(err.message || 'Failed to generate match score');
      }
    } finally {
      setLoading(false);
    }
  }, [jobId]);

  const rescore = useCallback(async () => {
    if (!jobId) return;
    setLoading(true);
    setError(null);
    try {
      const data = await api.scoreJob(jobId, true);
      setScore(data);
    } catch (err: any) {
      setError(err.message || 'Failed to re-score job');
    } finally {
      setLoading(false);
    }
  }, [jobId]);

  useEffect(() => {
    fetchScore();
  }, [fetchScore]);

  return { score, loading, error, refetch: fetchScore, rescore };
}
