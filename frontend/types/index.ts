export interface Job {
  id: string;
  user_id: string;
  company_id?: string;
  provider_name: string;
  external_id: string;
  fingerprint: string;
  title: string;
  company_name: string;
  location?: string;
  is_remote?: boolean;
  job_type?: string;
  salary_range?: string;
  url: string;
  description_text: string;
  posted_at?: string;
  required_skills?: string[];
  preferred_skills?: string[];
  tech_stack?: string[];
  experience_years_required?: number;
  created_at: string;
  updated_at: string;
}

export interface Company {
  id: string;
  name: string;
  canonical_key: string;
  domain?: string;
  website_url?: string;
  industry?: string;
  mission?: string;
  vision?: string;
  products_services?: Record<string, unknown> | string[];
  engineering_culture?: string;
  tech_stack?: string[];
  ai_adoption?: string;
  hiring_trends?: string;
  last_researched_at?: string;
  created_at: string;
  updated_at: string;
}

export interface PipelineRun {
  id: string;
  user_id: string;
  status: 'PENDING' | 'RUNNING' | 'COMPLETED' | 'FAILED';
  current_stage: string;
  search_window_hours: number;
  jobs_found: number;
  jobs_ranked: number;
  companies_researched: number;
  materials_prepared: number;
  tokens_used: number;
  error_message?: string;
  created_at: string;
  updated_at: string;
}

export interface AnalyticsSummary {
  jobs_found: number;
  jobs_ranked: number;
  average_match_score: number;
  average_ats_score: number;
  companies_researched: number;
  applications_prepared: number;
  pipeline_health: string;
  top_technology_trends: { name: string; count: number }[];
}

export * from './scoring';

