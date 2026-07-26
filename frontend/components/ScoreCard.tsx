'use client';

import React, { useState } from 'react';
import { ChevronDown, ChevronUp, AlertTriangle, CheckCircle2, ShieldAlert, Sparkles, RefreshCw, ExternalLink } from 'lucide-react';
import { MatchScore, DimensionScore } from '../types';

interface ScoreCardProps {
  score?: MatchScore | null;
  loading?: boolean;
  onRescore?: () => void;
  applyUrl?: string;
}

export const ScoreCard: React.FC<ScoreCardProps> = ({
  score,
  loading = false,
  onRescore,
  applyUrl,
}) => {
  const [expanded, setExpanded] = useState(false);

  if (loading) {
    return (
      <div className="p-6 bg-surface border border-border rounded-2xl animate-pulse space-y-4">
        <div className="flex items-center gap-4">
          <div className="w-16 h-16 rounded-full bg-gray-800" />
          <div className="space-y-2 flex-1">
            <div className="h-4 bg-gray-800 rounded w-1/3" />
            <div className="h-3 bg-gray-800 rounded w-1/2" />
          </div>
        </div>
      </div>
    );
  }

  if (!score) {
    return (
      <div className="p-6 bg-surface/50 border border-dashed border-gray-800 rounded-2xl text-center space-y-3">
        <Sparkles className="w-6 h-6 text-indigo-400 mx-auto" />
        <p className="text-sm font-medium text-gray-300">No Job Score Available</p>
        {onRescore && (
          <button
            onClick={onRescore}
            className="px-4 py-2 bg-indigo-600 hover:bg-indigo-500 text-white rounded-xl text-xs font-medium shadow transition"
          >
            Calculate Match Score
          </button>
        )}
      </div>
    );
  }

  const totalScore = Math.round(score.total_score);

  // Color coding logic
  const getScoreColor = (val: number) => {
    if (val >= 80) return { text: 'text-emerald-400', stroke: '#22c55e', bg: 'bg-emerald-500/10', border: 'border-emerald-500/30' };
    if (val >= 60) return { text: 'text-yellow-400', stroke: '#eab308', bg: 'bg-yellow-500/10', border: 'border-yellow-500/30' };
    if (val >= 40) return { text: 'text-orange-400', stroke: '#f97316', bg: 'bg-orange-500/10', border: 'border-orange-500/30' };
    return { text: 'text-red-400', stroke: '#ef4444', bg: 'bg-red-500/10', border: 'border-red-500/30' };
  };

  const theme = getScoreColor(totalScore);

  const getRecommendationBadge = (rec: string) => {
    switch (rec) {
      case 'strong_apply':
        return (
          <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-emerald-500/15 text-emerald-400 border border-emerald-500/30">
            <CheckCircle2 className="w-3.5 h-3.5" /> Strong Apply
          </span>
        );
      case 'apply':
        return (
          <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-indigo-500/15 text-indigo-400 border border-indigo-500/30">
            <Sparkles className="w-3.5 h-3.5" /> Apply
          </span>
        );
      case 'consider':
        return (
          <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-yellow-500/15 text-yellow-400 border border-yellow-500/30">
            <AlertTriangle className="w-3.5 h-3.5" /> Consider
          </span>
        );
      case 'skip':
      default:
        return (
          <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-red-500/15 text-red-400 border border-red-500/30">
            <ShieldAlert className="w-3.5 h-3.5" /> Skip
          </span>
        );
    }
  };

  const dimensionLabels: Record<string, string> = {
    skills_overlap: 'Skills Overlap',
    experience_level_fit: 'Experience Fit',
    company_culture_fit: 'Company Culture Fit',
    salary_alignment: 'Salary Alignment',
    location_flexibility: 'Location & Remote Fit',
  };

  const radius = 28;
  const circumference = 2 * Math.PI * radius;
  const strokeDashoffset = circumference - (totalScore / 100) * circumference;
  const isSkip = score.recommendation === 'skip';

  return (
    <div className={`p-6 bg-surface border border-border rounded-2xl shadow-xl space-y-5 transition-all`}>
      {/* Header & Score Gauge */}
      <div className="flex flex-col sm:flex-row items-center justify-between gap-4">
        <div className="flex items-center gap-4">
          {/* Circular Score Radial Gauge */}
          <div className="relative w-20 h-20 flex items-center justify-center">
            <svg className="w-full h-full transform -rotate-90" viewBox="0 0 70 70">
              <circle
                cx="35"
                cy="35"
                r={radius}
                className="stroke-gray-800"
                strokeWidth="6"
                fill="transparent"
              />
              <circle
                cx="35"
                cy="35"
                r={radius}
                stroke={theme.stroke}
                strokeWidth="6"
                strokeDasharray={circumference}
                strokeDashoffset={strokeDashoffset}
                strokeLinecap="round"
                fill="transparent"
                className="transition-all duration-1000 ease-out"
              />
            </svg>
            <div className="absolute inset-0 flex flex-col items-center justify-center text-center">
              <span className={`text-xl font-extrabold ${theme.text}`}>{totalScore}%</span>
            </div>
          </div>

          <div>
            <div className="flex items-center gap-2 mb-1">
              <h3 className="text-base font-bold text-white tracking-tight">Match Score</h3>
              {getRecommendationBadge(score.recommendation)}
            </div>
            <p className="text-xs text-gray-400">
              Calculated across candidate skills, experience level, salary, and culture alignment.
            </p>
          </div>
        </div>

        <div className="flex items-center gap-2 w-full sm:w-auto">
          {onRescore && (
            <button
              onClick={onRescore}
              className="p-2.5 bg-gray-800 hover:bg-gray-700 text-gray-300 rounded-xl text-xs font-medium border border-gray-700 transition"
              title="Re-calculate Score"
            >
              <RefreshCw className="w-4 h-4" />
            </button>
          )}

          {applyUrl && (
            <a
              href={isSkip ? undefined : applyUrl}
              target="_blank"
              rel="noopener noreferrer"
              className={`flex-1 sm:flex-none flex items-center justify-center gap-1.5 px-4 py-2.5 rounded-xl text-xs font-semibold shadow transition ${
                isSkip
                  ? 'bg-gray-800 text-gray-500 cursor-not-allowed border border-gray-700/50'
                  : 'bg-indigo-600 hover:bg-indigo-500 text-white'
              }`}
              onClick={(e) => {
                if (isSkip) e.preventDefault();
              }}
            >
              {isSkip ? 'Application Not Recommended' : 'Apply Now'} <ExternalLink className="w-3.5 h-3.5" />
            </a>
          )}
        </div>
      </div>

      {/* Accordion Toggle */}
      <button
        onClick={() => setExpanded(!expanded)}
        className="w-full flex items-center justify-between py-2 text-xs font-semibold text-gray-400 hover:text-white transition border-t border-border/50 pt-4"
      >
        <span>Dimension Breakdown & Reasoning</span>
        {expanded ? <ChevronUp className="w-4 h-4" /> : <ChevronDown className="w-4 h-4" />}
      </button>

      {/* Accordion Content */}
      {expanded && (
        <div className="space-y-3 pt-2">
          {score.dimensions.map((dim: DimensionScore, idx: number) => {
            const dimTheme = getScoreColor(dim.score);
            return (
              <div
                key={idx}
                className="p-3.5 bg-gray-900/60 border border-gray-800 rounded-xl space-y-2"
              >
                <div className="flex items-center justify-between">
                  <span className="text-xs font-bold text-gray-200">
                    {dimensionLabels[dim.dimension] || dim.dimension}
                  </span>
                  <div className="flex items-center gap-2">
                    <span className="text-[11px] text-gray-400">Weight: {Math.round(dim.weight * 100)}%</span>
                    <span className={`text-xs font-extrabold ${dimTheme.text}`}>
                      {Math.round(dim.score)}/100
                    </span>
                  </div>
                </div>

                {/* Progress bar */}
                <div className="w-full h-1.5 bg-gray-800 rounded-full overflow-hidden">
                  <div
                    className="h-full rounded-full transition-all duration-500"
                    style={{
                      width: `${dim.score}%`,
                      backgroundColor: dimTheme.stroke,
                    }}
                  />
                </div>

                <p className="text-xs text-gray-400 leading-relaxed pt-0.5">{dim.reasoning}</p>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
};
