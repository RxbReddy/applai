'use client';

import { ListTodo, CheckCircle2, Clock } from 'lucide-react';

export default function QueuePage() {
  const queueItems = [
    {
      title: 'Principal AI Systems Engineer',
      company: 'Antigravity AI',
      score: '92.5%',
      status: 'Ready To Apply',
      resumeReady: true,
      coverLetterReady: true,
    },
    {
      title: 'Senior Staff Backend Engineer',
      company: 'Stripe',
      score: '88.0%',
      status: 'Resume Ready',
      resumeReady: true,
      coverLetterReady: false,
    },
  ];

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-white tracking-tight">Application Preparation Queue</h1>
        <p className="text-sm text-gray-400">High-probability opportunities with fully prepared application packages.</p>
      </div>

      <div className="space-y-4">
        {queueItems.map((item, idx) => (
          <div key={idx} className="p-6 bg-surface border border-border rounded-2xl flex items-center justify-between">
            <div className="space-y-1">
              <div className="flex items-center gap-3">
                <h3 className="text-base font-bold text-white">{item.title}</h3>
                <span className="text-xs font-semibold px-2.5 py-0.5 rounded-md bg-indigo-500/10 text-indigo-400 border border-indigo-500/30">
                  {item.company}
                </span>
              </div>
              <p className="text-xs text-gray-400">Job Score: {item.score}</p>
            </div>

            <div className="flex items-center gap-6">
              <div className="flex gap-2 text-xs">
                <span className={`px-2.5 py-1 rounded-md flex items-center gap-1 ${item.resumeReady ? 'bg-emerald-500/10 text-emerald-400 border border-emerald-500/20' : 'bg-gray-800 text-gray-500'}`}>
                  <CheckCircle2 className="w-3.5 h-3.5" /> Resume Tailored
                </span>
                <span className={`px-2.5 py-1 rounded-md flex items-center gap-1 ${item.coverLetterReady ? 'bg-emerald-500/10 text-emerald-400 border border-emerald-500/20' : 'bg-gray-800 text-gray-500'}`}>
                  <CheckCircle2 className="w-3.5 h-3.5" /> Cover Letter Ready
                </span>
              </div>
              <span className="px-3 py-1 bg-indigo-600 text-white font-semibold text-xs rounded-lg shadow">
                {item.status}
              </span>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
