'use client';

import { CheckSquare, AlertCircle, CheckCircle2 } from 'lucide-react';

export default function ATSPage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-white tracking-tight">ATS Audit & Optimization Reports</h1>
        <p className="text-sm text-gray-400">Strictly truthful phrasing and keyword alignment reports.</p>
      </div>

      <div className="p-6 bg-surface border border-border rounded-2xl space-y-4">
        <div className="flex items-center justify-between">
          <div>
            <h3 className="text-base font-bold text-white">ATS Audit: Principal AI Systems Engineer (Antigravity AI)</h3>
            <p className="text-xs text-gray-400">Evaluation against Master Resume</p>
          </div>
          <span className="text-xl font-bold text-emerald-400">85% ATS Score</span>
        </div>

        <div className="grid grid-cols-2 gap-4">
          <div className="p-4 bg-gray-900/60 rounded-xl border border-gray-800 space-y-2">
            <p className="text-xs font-semibold text-emerald-400 flex items-center gap-1">
              <CheckCircle2 className="w-4 h-4" /> Matched Keywords (4)
            </p>
            <div className="flex flex-wrap gap-1">
              {['Python', 'FastAPI', 'API Design', 'Distributed Systems'].map((kw, i) => (
                <span key={i} className="px-2 py-0.5 bg-emerald-500/10 text-emerald-300 rounded text-xs">
                  {kw}
                </span>
              ))}
            </div>
          </div>

          <div className="p-4 bg-gray-900/60 rounded-xl border border-gray-800 space-y-2">
            <p className="text-xs font-semibold text-amber-400 flex items-center gap-1">
              <AlertCircle className="w-4 h-4" /> Recommended Phrasing Tweaks (2)
            </p>
            <p className="text-xs text-gray-300">Move FastAPI to top of skills summary block.</p>
          </div>
        </div>
      </div>
    </div>
  );
}
