'use client';

import { useState, useEffect } from 'react';
import { Search, Building, MapPin, ExternalLink, RefreshCw, Briefcase } from 'lucide-react';
import { api } from '../../../lib/api';
import { Job } from '../../../types';
import { ScoreCard } from '../../../components/ScoreCard';
import { useJobScore } from '../../../lib/useJobScore';

// ─── Job Detail Modal with inline AI Match Score ───────────────────────────
function JobDetailModal({ job, onClose }: { job: Job; onClose: () => void }) {
  const { score, loading, rescore } = useJobScore(job.id);

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/70 backdrop-blur-sm">
      <div className="bg-surface border border-border rounded-2xl max-w-3xl w-full p-6 space-y-5 max-h-[85vh] overflow-y-auto">
        {/* Header */}
        <div className="flex items-start justify-between">
          <div>
            <h2 className="text-xl font-bold text-white">{job.title}</h2>
            <p className="text-sm text-gray-400">{job.company_name} &bull; {job.location || 'Remote'}</p>
          </div>
          <button
            onClick={onClose}
            className="text-gray-400 hover:text-white p-1 font-bold text-lg leading-none"
            aria-label="Close modal"
          >
            &#x2715;
          </button>
        </div>

        {/* AI Match Score Card */}
        <ScoreCard score={score} loading={loading} onRescore={rescore} applyUrl={job.url} />

        {/* Meta */}
        <div className="p-4 bg-gray-900/60 rounded-xl border border-gray-800 space-y-1 text-xs">
          <p className="text-gray-400">
            Fingerprint: <code className="text-indigo-400">{job.fingerprint}</code>
          </p>
          {job.salary_range && (
            <p className="text-emerald-400 font-semibold">Salary: {job.salary_range}</p>
          )}
        </div>

        {/* Description */}
        <div className="space-y-2">
          <h4 className="text-xs font-bold text-gray-400 uppercase tracking-wider">Job Description</h4>
          <p className="text-xs text-gray-300 whitespace-pre-wrap leading-relaxed">
            {job.description_text}
          </p>
        </div>

        <div className="flex justify-end gap-3 pt-4 border-t border-border">
          <button
            onClick={onClose}
            className="px-4 py-2 bg-gray-800 text-gray-300 rounded-xl text-xs font-semibold hover:bg-gray-700 transition"
          >
            Close
          </button>
        </div>
      </div>
    </div>
  );
}

// ─── Jobs Page ─────────────────────────────────────────────────────────────
export default function JobsPage() {
  const [jobs, setJobs] = useState<Job[]>([]);
  const [loading, setLoading] = useState(true);
  const [searchQuery, setSearchQuery] = useState('');
  const [remoteOnly, setRemoteOnly] = useState(false);
  const [selectedJob, setSelectedJob] = useState<Job | null>(null);

  const loadJobs = async () => {
    setLoading(true);
    try {
      const data = await api.getJobs({ q: searchQuery || undefined, remote_only: remoteOnly || undefined });
      setJobs(data);
    } catch (err) {
      console.error('Failed to load jobs', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadJobs();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [remoteOnly]);

  const handleSearchSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    loadJobs();
  };

  return (
    <div className="space-y-6">
      {/* Page Header */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-white tracking-tight">Aggregated Opportunities</h1>
          <p className="text-sm text-gray-400">
            Multi-provider job search engine — normalized, deduplicated, and AI-scored.
          </p>
        </div>
        <button
          onClick={loadJobs}
          className="flex items-center gap-2 px-4 py-2 bg-gray-800 hover:bg-gray-700 text-gray-200 text-xs font-semibold rounded-xl border border-gray-700 transition"
        >
          <RefreshCw className={`w-3.5 h-3.5 ${loading ? 'animate-spin' : ''}`} />
          Refresh Jobs
        </button>
      </div>

      {/* Search & Filter Bar */}
      <form onSubmit={handleSearchSubmit} className="flex flex-col sm:flex-row items-center gap-3">
        <div className="relative flex-1 w-full">
          <Search className="w-4 h-4 text-gray-400 absolute left-3.5 top-3" />
          <input
            type="text"
            placeholder="Search jobs by title, company, or skills..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="w-full pl-10 pr-4 py-2 bg-surface border border-border rounded-xl text-sm text-white placeholder-gray-500 focus:outline-none focus:border-indigo-500 transition"
          />
        </div>

        <div className="flex items-center gap-3 w-full sm:w-auto">
          <label className="flex items-center gap-2 px-3 py-2 bg-surface border border-border rounded-xl text-xs font-medium text-gray-300 cursor-pointer select-none">
            <input
              type="checkbox"
              checked={remoteOnly}
              onChange={(e) => setRemoteOnly(e.target.checked)}
              className="rounded border-gray-700 bg-gray-900 text-indigo-600 focus:ring-indigo-500"
            />
            Remote Only
          </label>
          <button
            type="submit"
            className="px-5 py-2 bg-indigo-600 hover:bg-indigo-500 text-white font-medium rounded-xl text-xs shadow-md transition"
          >
            Search
          </button>
        </div>
      </form>

      {/* Job Listings */}
      {loading ? (
        <div className="p-12 text-center text-gray-500 text-sm animate-pulse">Loading opportunities...</div>
      ) : jobs.length === 0 ? (
        <div className="p-12 text-center border border-dashed border-gray-800 rounded-2xl bg-surface/50 space-y-3">
          <Briefcase className="w-8 h-8 text-gray-600 mx-auto" />
          <p className="text-gray-300 font-medium text-sm">No jobs found matching search criteria.</p>
          <p className="text-gray-500 text-xs">
            Run the pipeline from Dashboard to discover new listings.
          </p>
        </div>
      ) : (
        <div className="space-y-4">
          {jobs.map((job) => (
            <div
              key={job.id}
              className="p-6 bg-surface border border-border rounded-2xl flex flex-col md:flex-row md:items-center justify-between gap-4 hover:border-indigo-500/40 transition-all"
            >
              <div className="space-y-2 flex-1 min-w-0">
                <div className="flex items-center gap-3 flex-wrap">
                  <h3 className="text-lg font-bold text-white">{job.title}</h3>
                  <span className="px-2.5 py-0.5 rounded-full text-[11px] font-semibold bg-indigo-500/10 text-indigo-400 border border-indigo-500/20 whitespace-nowrap">
                    {job.provider_name}
                  </span>
                </div>

                <div className="flex flex-wrap items-center gap-4 text-xs text-gray-400">
                  <span className="flex items-center gap-1">
                    <Building className="w-3.5 h-3.5" /> {job.company_name}
                  </span>
                  <span className="flex items-center gap-1">
                    <MapPin className="w-3.5 h-3.5" /> {job.location || 'Remote'}
                  </span>
                  {job.salary_range && (
                    <span className="text-emerald-400 font-medium">{job.salary_range}</span>
                  )}
                </div>

                {job.required_skills && job.required_skills.length > 0 && (
                  <div className="flex flex-wrap gap-1.5 pt-1">
                    {job.required_skills.slice(0, 8).map((skill, idx) => (
                      <span
                        key={idx}
                        className="px-2 py-0.5 bg-gray-800 text-gray-300 rounded-md text-[11px] font-medium border border-gray-700"
                      >
                        {skill}
                      </span>
                    ))}
                    {job.required_skills.length > 8 && (
                      <span className="px-2 py-0.5 bg-gray-800 text-gray-500 rounded-md text-[11px] border border-gray-700">
                        +{job.required_skills.length - 8} more
                      </span>
                    )}
                  </div>
                )}
              </div>

              <div className="flex items-center gap-3 flex-shrink-0">
                <button
                  onClick={() => setSelectedJob(job)}
                  className="px-4 py-2 bg-gray-800 hover:bg-gray-700 text-white rounded-xl text-xs font-medium border border-gray-700 transition whitespace-nowrap"
                >
                  View &amp; Match Score
                </button>
                <a
                  href={job.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="flex items-center gap-1.5 px-4 py-2 bg-indigo-600 hover:bg-indigo-500 text-white rounded-xl text-xs font-medium shadow transition whitespace-nowrap"
                >
                  Apply <ExternalLink className="w-3.5 h-3.5" />
                </a>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* Job Detail Modal */}
      {selectedJob && (
        <JobDetailModal job={selectedJob} onClose={() => setSelectedJob(null)} />
      )}
    </div>
  );
}
