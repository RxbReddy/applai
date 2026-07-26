'use client';

import { useState, useEffect } from 'react';
import { Play, Briefcase, Building2, Target, CheckCircle2, RefreshCw } from 'lucide-react';
import { api } from '../../lib/api';
import { PipelineRun } from '../../types';

export default function DashboardPage() {
  const [pipeline, setPipeline] = useState<PipelineRun | null>(null);
  const [loading, setLoading] = useState(false);

  const handleTriggerRun = async () => {
    setLoading(true);
    try {
      const run = await api.triggerPipeline(6);
      setPipeline(run);
    } catch (err) {
      console.error('Failed to trigger pipeline', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-8">
      {/* Header Banner */}
      <div className="flex items-center justify-between p-6 bg-gradient-to-r from-indigo-900/40 via-surface to-surface border border-indigo-500/20 rounded-2xl">
        <div>
          <h1 className="text-2xl font-bold text-white tracking-tight">Interview Opportunity Command Center</h1>
          <p className="text-sm text-gray-400 mt-1">
            Optimized for high-probability interview conversion. Automated 6-hour pipeline search active.
          </p>
        </div>
        <button
          onClick={handleTriggerRun}
          disabled={loading}
          className="flex items-center gap-2 px-5 py-2.5 bg-indigo-600 hover:bg-indigo-500 disabled:opacity-50 text-white font-medium rounded-xl shadow-lg shadow-indigo-600/20 transition-all"
        >
          {loading ? <RefreshCw className="w-4 h-4 animate-spin" /> : <Play className="w-4 h-4 fill-current" />}
          {loading ? 'Running Pipeline...' : 'Run Pipeline Now'}
        </button>
      </div>

      {/* Pipeline Progress Monitor */}
      {pipeline && (
        <div className="p-4 bg-gray-900/60 border border-gray-800 rounded-xl flex items-center justify-between">
          <div className="flex items-center gap-3">
            <span className={`w-3 h-3 rounded-full ${pipeline.status === 'COMPLETED' ? 'bg-emerald-500' : 'bg-indigo-500 animate-ping'}`} />
            <div>
              <p className="text-xs font-semibold text-gray-300">Latest Pipeline Execution ({pipeline.status})</p>
              <p className="text-sm font-medium text-white">Current Stage: {pipeline.current_stage}</p>
            </div>
          </div>
          <div className="flex gap-6 text-xs text-gray-400">
            <span>Found: <strong className="text-white">{pipeline.jobs_found}</strong></span>
            <span>Researched: <strong className="text-white">{pipeline.companies_researched}</strong></span>
            <span>Ranked: <strong className="text-white">{pipeline.jobs_ranked}</strong></span>
          </div>
        </div>
      )}

      {/* Metrics Grid */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
        <div className="p-5 bg-surface border border-border rounded-xl space-y-2">
          <div className="flex items-center justify-between text-gray-400">
            <span className="text-xs font-semibold uppercase tracking-wider">Jobs Aggregated</span>
            <Briefcase className="w-4 h-4 text-indigo-400" />
          </div>
          <p className="text-2xl font-bold text-white">142</p>
          <p className="text-xs text-emerald-400">↑ 18 new in last 6 hours</p>
        </div>

        <div className="p-5 bg-surface border border-border rounded-xl space-y-2">
          <div className="flex items-center justify-between text-gray-400">
            <span className="text-xs font-semibold uppercase tracking-wider">Companies Intel</span>
            <Building2 className="w-4 h-4 text-emerald-400" />
          </div>
          <p className="text-2xl font-bold text-white">34</p>
          <p className="text-xs text-gray-400">Cached & normalized</p>
        </div>

        <div className="p-5 bg-surface border border-border rounded-xl space-y-2">
          <div className="flex items-center justify-between text-gray-400">
            <span className="text-xs font-semibold uppercase tracking-wider">Avg Match Score</span>
            <Target className="w-4 h-4 text-amber-400" />
          </div>
          <p className="text-2xl font-bold text-white">84.2%</p>
          <p className="text-xs text-emerald-400">Top threshold ≥ 72.0%</p>
        </div>

        <div className="p-5 bg-surface border border-border rounded-xl space-y-2">
          <div className="flex items-center justify-between text-gray-400">
            <span className="text-xs font-semibold uppercase tracking-wider">Queue Ready</span>
            <CheckCircle2 className="w-4 h-4 text-sky-400" />
          </div>
          <p className="text-2xl font-bold text-white">18</p>
          <p className="text-xs text-gray-400">Tailored materials prepared</p>
        </div>
      </div>
    </div>
  );
}
