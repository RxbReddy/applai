'use client';

import { BarChart3, TrendingUp } from 'lucide-react';

export default function AnalyticsPage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-white tracking-tight">Pipeline Analytics & Market Intelligence</h1>
        <p className="text-sm text-gray-400">Opportunity statistics, match score distributions, and tech trends.</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="p-6 bg-surface border border-border rounded-2xl space-y-4">
          <h3 className="text-base font-bold text-white flex items-center gap-2">
            <TrendingUp className="w-4 h-4 text-indigo-400" /> Top In-Demand Technologies
          </h3>
          <div className="space-y-2">
            {[
              { name: 'Python 3.12', count: 88 },
              { name: 'FastAPI', count: 64 },
              { name: 'Next.js 15', count: 52 },
              { name: 'PostgreSQL', count: 48 },
              { name: 'Docker', count: 42 },
            ].map((t, idx) => (
              <div key={idx} className="flex items-center justify-between p-2.5 bg-gray-900/60 rounded-xl border border-gray-800 text-xs">
                <span className="font-semibold text-gray-200">{t.name}</span>
                <span className="text-indigo-400 font-bold">{t.count} listings</span>
              </div>
            ))}
          </div>
        </div>

        <div className="p-6 bg-surface border border-border rounded-2xl space-y-4">
          <h3 className="text-base font-bold text-white flex items-center gap-2">
            <BarChart3 className="w-4 h-4 text-emerald-400" /> Pipeline Efficiency
          </h3>
          <div className="space-y-3 text-xs">
            <div className="p-3 bg-gray-900/60 rounded-xl border border-gray-800 flex justify-between">
              <span className="text-gray-400">Jobs Aggregated:</span>
              <span className="font-bold text-white">142</span>
            </div>
            <div className="p-3 bg-gray-900/60 rounded-xl border border-gray-800 flex justify-between">
              <span className="text-gray-400">Qualified (Match ≥ 72%):</span>
              <span className="font-bold text-emerald-400">89 (62.6%)</span>
            </div>
            <div className="p-3 bg-gray-900/60 rounded-xl border border-gray-800 flex justify-between">
              <span className="text-gray-400">Average Match Score:</span>
              <span className="font-bold text-amber-400">84.2%</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
