import { Job, PipelineRun, AnalyticsSummary, Company, MatchScore } from '../types';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

async function fetcher<T>(endpoint: string, options?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    headers: {
      'Content-Type': 'application/json',
      ...options?.headers,
    },
    ...options,
  });

  if (!response.ok) {
    throw new Error(`API error ${response.status}: ${response.statusText}`);
  }

  return response.json();
}

export const api = {
  // Jobs
  getJobs: (params?: { q?: string; company?: string; remote_only?: boolean }) => {
    const query = new URLSearchParams();
    if (params?.q) query.append('q', params.q);
    if (params?.company) query.append('company', params.company);
    if (params?.remote_only) query.append('remote_only', 'true');
    const queryString = query.toString() ? `?${query.toString()}` : '';
    return fetcher<Job[]>(`/jobs${queryString}`);
  },

  // Scoring
  scoreJob: (jobId: string, forceRefresh = false) => {
    const query = forceRefresh ? '?force_refresh=true' : '';
    return fetcher<MatchScore>(`/jobs/${jobId}/score${query}`, { method: 'POST' });
  },
  getJobScore: (jobId: string) => fetcher<MatchScore>(`/jobs/${jobId}/score`),
  getScoredJobs: (params?: { skip?: number; limit?: number }) => {
    const query = new URLSearchParams();
    if (params?.skip !== undefined) query.append('skip', params.skip.toString());
    if (params?.limit !== undefined) query.append('limit', params.limit.toString());
    const queryString = query.toString() ? `?${query.toString()}` : '';
    return fetcher<MatchScore[]>(`/jobs/scored${queryString}`);
  },

  // Companies
  getCompanies: () => fetcher<Company[]>('/companies'),
  getCompany: (id: string) => fetcher<Company>(`/companies/${id}`),
  researchCompany: (name: string, domain?: string) => {
    const query = new URLSearchParams({ company_name: name });
    if (domain) query.append('domain', domain);
    return fetcher<Company>(`/companies/research?${query.toString()}`, { method: 'POST' });
  },

  // Pipeline
  triggerPipeline: (searchHours = 6) =>
    fetcher<PipelineRun>('/pipeline/trigger', {
      method: 'POST',
      body: JSON.stringify({ search_hours: searchHours }),
    }),
  getLatestPipelineStatus: () => fetcher<PipelineRun | null>('/pipeline/status/latest'),

  // Analytics
  getAnalyticsSummary: () => fetcher<AnalyticsSummary>('/analytics/summary'),
};

