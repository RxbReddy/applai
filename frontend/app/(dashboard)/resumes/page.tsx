'use client';

import { FileText, Upload, Star, CheckCircle } from 'lucide-react';

export default function ResumesPage() {
  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-white tracking-tight">Resume Library & Versions</h1>
          <p className="text-sm text-gray-400">Master resume source of truth and tailored job-specific versions.</p>
        </div>
        <button className="flex items-center gap-2 px-4 py-2 bg-indigo-600 hover:bg-indigo-500 text-white rounded-xl text-xs font-semibold shadow-md transition">
          <Upload className="w-4 h-4" /> Upload Master Resume
        </button>
      </div>

      <div className="p-6 bg-surface border border-indigo-500/30 rounded-2xl flex items-center justify-between">
        <div className="flex items-center gap-4">
          <div className="p-3 bg-indigo-600/20 text-indigo-400 rounded-xl border border-indigo-500/30">
            <FileText className="w-6 h-6" />
          </div>
          <div>
            <div className="flex items-center gap-2">
              <h3 className="text-base font-bold text-white">Master_Resume_Principal_Engineer_2026.pdf</h3>
              <span className="px-2 py-0.5 bg-amber-500/10 text-amber-400 text-[10px] font-bold rounded-md border border-amber-500/30 flex items-center gap-1">
                <Star className="w-3 h-3 fill-current" /> MASTER SOURCE
              </span>
            </div>
            <p className="text-xs text-gray-400 mt-1">Structured parsed profile active • Last updated 2 hours ago</p>
          </div>
        </div>
        <span className="px-3 py-1 bg-emerald-500/10 text-emerald-400 text-xs font-semibold rounded-lg border border-emerald-500/20 flex items-center gap-1">
          <CheckCircle className="w-3.5 h-3.5" /> Parsed & Validated
        </span>
      </div>
    </div>
  );
}
