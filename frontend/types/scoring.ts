export type DimensionName =
  | 'skills_overlap'
  | 'experience_level_fit'
  | 'company_culture_fit'
  | 'salary_alignment'
  | 'location_flexibility';

export interface DimensionScore {
  dimension: DimensionName;
  score: number;
  weight: number;
  reasoning: string;
}

export type MatchRecommendation = 'strong_apply' | 'apply' | 'consider' | 'skip';

export interface MatchScore {
  job_id: string;
  user_id: string;
  total_score: number;
  dimensions: DimensionScore[];
  recommendation: MatchRecommendation;
  created_at: string;
}
