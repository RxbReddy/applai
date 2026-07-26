'use client';

import { useState, useEffect } from 'react';
import {
  Building2, Cpu, Globe, ChevronRight, RefreshCw,
  Sparkles, Clock, TrendingUp, Plus
} from 'lucide-react';
import { api } from '../../../lib/api';
import { Company } from '../../../types';

const AI_ADOPTION_COLOR: Record<string, string> = {
  'Core Product': 'text-violet-400 bg-violet-500/10 border-violet-500/30',
  'High (Internal Tools)': 'text-indigo-400 bg-indigo-500/10 border-indigo-500/30',
  'Medium (Exploring)': 'text-amber-400 bg-amber-500/10 border-amber-500/30',
  'Low': 'text-gray-400 bg-gray-800 border-gray-700',
  'Unknown': 'text-gray-500 bg-gray-900 border-gray-800',
};

export default function CompaniesPage() {
  const [companies, setCompanies] = useState<Company[]>([]);
  const [loading, setLoading] = useState(true);
  const [selected, setSelected] = useState<Company | null>(null);
  const [researching, setResearching] = useState(false);
  const [newCompanyName, setNewCompanyName] = useState('');

  const loadCompanies = async () => {
    setLoading(true);
    try {
      const data = await api.getCompanies();
      setCompanies(data);
    } catch (err) {
      console.error('Failed to load companies', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { loadCompanies(); }, []);

  const handleResearch = async () => {
    if (!newCompanyName.trim()) return;
    setResearching(true);
    try {
      const result = await api.researchCompany(newCompanyName.trim());
      setCompanies(prev => {
        const idx = prev.findIndex(c => c.id === result.id);
        if (idx >= 0) {
          const updated = [...prev];
          updated[idx] = result;
          return updated;
        }
        return [result, ...prev];
      });
      setNewCompanyName('');
      setSelected(result);
    } catch (err) {
      console.error('Research failed', err);
    } finally {
      setResearching(false);
    }
  };

  const aiAdoptionClass = (val?: string) =>
    AI_ADOPTION_COLOR[val || 'Unknown'] || AI_ADOPTION_COLOR['Unknown'];

  const formatDate = (iso?: string) => {
    if (!iso) return 'Never';
    return new Date(iso).toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' });
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-white tracking-tight">Company Intelligence Cache</h1>
          <p className="text-sm text-gray-400">AI-researched company profiles. Auto-refreshed every 7 days.</p>
        </div>
        <button onClick={loadCompanies} className="flex items-center gap-2 px-4 py-2 bg-gray-800 hover:bg-gray-700 text-gray-200 text-xs font-semibold rounded-xl border border-gray-700 transition self-start md:self-auto">
          <RefreshCw className={`w-3.5 h-3.5 ${loading ? 'animate-spin' : ''}`} /> Refresh
        </button>
      </div>

      {/* Research a New Company */}
      <div className="flex items-center gap-3 p-4 bg-surface border border-border rounded-xl">
        <Sparkles className="w-4 h-4 text-indigo-400 shrink-0" />
        <input
          type="text"
          placeholder="Research a company by name (e.g. Stripe, Vercel, Anthropic)..."
          value={newCompanyName}
          onChange={(e) => setNewCompanyName(e.target.value)}
          onKeyDown={(e) => e.key === 'Enter' && handleResearch()}
          className="flex-1 bg-transparent text-sm text-white placeholder-gray-500 focus:outline-none"
        />
        <button
          onClick={handleResearch}
          disabled={researching || !newCompanyName.trim()}
          className="flex items-center gap-1.5 px-4 py-1.5 bg-indigo-600 hover:bg-indigo-500 disabled:opacity-40 text-white rounded-lg text-xs font-semibold transition"
        >
          {researching ? <RefreshCw className="w-3 h-3 animate-spin" /> : <Plus className="w-3 h-3" />}
          {researching ? 'Researching...' : 'Research'}
        </button>
      </div>

      {/* Company Grid */}
      {loading ? (
        <div className="p-12 text-center text-gray-500 text-sm animate-pulse">Loading company intelligence cache...</div>
      ) : companies.length === 0 ? (
        <div className="p-12 text-center border border-dashed border-gray-800 rounded-2xl bg-surface/50 space-y-3">
          <Building2 className="w-8 h-8 text-gray-600 mx-auto" />
          <p className="text-gray-300 font-medium text-sm">No companies researched yet.</p>
          <p className="text-gray-500 text-xs">Run the pipeline from Dashboard or search above to build intelligence cache.</p>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-4">
          {companies.map((company) => (
            <div
              key={company.id}
              onClick={() => setSelected(company)}
              className="p-5 bg-surface border border-border rounded-2xl space-y-3 cursor-pointer hover:border-indigo-500/40 transition-all group"
            >
              <div className="flex items-start justify-between">
                <div className="flex items-center gap-3">
                  <div className="p-2 bg-indigo-600/20 text-indigo-400 rounded-xl border border-indigo-500/30">
                    <Building2 className="w-4 h-4" />
                  </div>
                  <div>
                    <h3 className="text-sm font-bold text-white group-hover:text-indigo-300 transition">{company.name}</h3>
                    <p className="text-[11px] text-gray-500">{company.industry || 'Industry unknown'}</p>
                  </div>
                </div>
                <ChevronRight className="w-4 h-4 text-gray-600 group-hover:text-indigo-400 transition" />
              </div>

              {company.ai_adoption && (
                <span className={`inline-flex items-center gap-1 px-2.5 py-0.5 rounded-md text-[11px] font-semibold border ${aiAdoptionClass(company.ai_adoption)}`}>
                  <Sparkles className="w-3 h-3" /> AI: {company.ai_adoption}
                </span>
              )}

              {company.mission && (
                <p className="text-[12px] text-gray-400 line-clamp-2">{company.mission}</p>
              )}

              {company.tech_stack && company.tech_stack.length > 0 && (
                <div className="flex flex-wrap gap-1">
                  {company.tech_stack.slice(0, 5).map((tech, i) => (
                    <span key={i} className="px-2 py-0.5 bg-gray-800 text-gray-300 rounded text-[11px] border border-gray-700">
                      {tech}
                    </span>
                  ))}
                  {company.tech_stack.length > 5 && (
                    <span className="px-2 py-0.5 text-gray-500 text-[11px]">+{company.tech_stack.length - 5}</span>
                  )}
                </div>
              )}

              <div className="flex items-center gap-1 text-[11px] text-gray-600 pt-1 border-t border-border">
                <Clock className="w-3 h-3" />
                Researched {formatDate(company.last_researched_at)}
              </div>
            </div>
          ))}
        </div>
      )}

      {/* Company Detail Modal */}
      {selected && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/70 backdrop-blur-sm">
          <div className="bg-surface border border-border rounded-2xl max-w-2xl w-full p-6 space-y-5 max-h-[85vh] overflow-y-auto">
            {/* Header */}
            <div className="flex items-start justify-between">
              <div className="flex items-center gap-3">
                <div className="p-2.5 bg-indigo-600/20 text-indigo-400 rounded-xl border border-indigo-500/30">
                  <Building2 className="w-5 h-5" />
                </div>
                <div>
                  <h2 className="text-xl font-bold text-white">{selected.name}</h2>
                  <p className="text-sm text-gray-400">{selected.industry || 'Technology'}</p>
                </div>
              </div>
              <button onClick={() => setSelected(null)} className="text-gray-500 hover:text-white p-1 transition">✕</button>
            </div>

            {selected.ai_adoption && (
              <span className={`inline-flex items-center gap-1.5 px-3 py-1 rounded-lg text-xs font-semibold border ${aiAdoptionClass(selected.ai_adoption)}`}>
                <Sparkles className="w-3.5 h-3.5" /> AI Adoption: {selected.ai_adoption}
              </span>
            )}

            {/* Mission & Vision */}
            {(selected.mission || selected.vision) && (
              <div className="p-4 bg-gray-900/60 rounded-xl border border-gray-800 space-y-2">
                {selected.mission && (
                  <div>
                    <p className="text-[11px] font-bold text-gray-500 uppercase tracking-wider">Mission</p>
                    <p className="text-sm text-gray-200 mt-1">{selected.mission}</p>
                  </div>
                )}
                {selected.vision && (
                  <div>
                    <p className="text-[11px] font-bold text-gray-500 uppercase tracking-wider mt-2">Vision</p>
                    <p className="text-sm text-gray-200 mt-1">{selected.vision}</p>
                  </div>
                )}
              </div>
            )}

            {/* Engineering Culture */}
            {selected.engineering_culture && (
              <div>
                <p className="text-xs font-bold text-gray-400 uppercase tracking-wider mb-2">Engineering Culture</p>
                <p className="text-sm text-gray-300">{selected.engineering_culture}</p>
              </div>
            )}

            {/* Tech Stack */}
            {selected.tech_stack && selected.tech_stack.length > 0 && (
              <div>
                <p className="text-xs font-bold text-gray-400 uppercase tracking-wider mb-2 flex items-center gap-1.5">
                  <Cpu className="w-3.5 h-3.5" /> Tech Stack
                </p>
                <div className="flex flex-wrap gap-1.5">
                  {selected.tech_stack.map((tech, i) => (
                    <span key={i} className="px-2.5 py-1 bg-gray-800 text-gray-200 rounded-md text-xs font-medium border border-gray-700">
                      {tech}
                    </span>
                  ))}
                </div>
              </div>
            )}

            {/* Hiring Trends */}
            {selected.hiring_trends && (
              <div>
                <p className="text-xs font-bold text-gray-400 uppercase tracking-wider mb-2 flex items-center gap-1.5">
                  <TrendingUp className="w-3.5 h-3.5" /> Hiring Trends
                </p>
                <p className="text-sm text-gray-300">{selected.hiring_trends}</p>
              </div>
            )}

            {/* Footer Meta */}
            <div className="pt-4 border-t border-border flex items-center justify-between text-[11px] text-gray-600">
              <span className="flex items-center gap-1">
                <Clock className="w-3 h-3" />
                Last researched: {formatDate(selected.last_researched_at)}
              </span>
              <span className="font-mono text-indigo-500/70">key: {selected.canonical_key}</span>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
