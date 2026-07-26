'use client';

import { Settings, Sliders, Cpu, Bell } from 'lucide-react';

export default function SettingsPage() {
  return (
    <div className="space-y-6 max-w-4xl">
      <div>
        <h1 className="text-2xl font-bold text-white tracking-tight">System & Pipeline Settings</h1>
        <p className="text-sm text-gray-400">Configure provider keys, scoring thresholds, and search filters.</p>
      </div>

      <div className="space-y-6">
        <div className="p-6 bg-surface border border-border rounded-2xl space-y-4">
          <h3 className="text-base font-bold text-white flex items-center gap-2">
            <Sliders className="w-4 h-4 text-indigo-400" /> Pipeline Thresholds
          </h3>
          <div className="space-y-3 text-sm">
            <div>
              <label className="text-xs font-semibold text-gray-300">Minimum Job Match Score Threshold (%):</label>
              <input
                type="number"
                defaultValue={72}
                className="mt-1 w-full p-2.5 bg-gray-900 border border-gray-800 rounded-xl text-white text-xs"
              />
            </div>
            <div>
              <label className="text-xs font-semibold text-gray-300">Target Search Cadence (Hours):</label>
              <input
                type="number"
                defaultValue={6}
                className="mt-1 w-full p-2.5 bg-gray-900 border border-gray-800 rounded-xl text-white text-xs"
              />
            </div>
          </div>
        </div>

        <div className="p-6 bg-surface border border-border rounded-2xl space-y-4">
          <h3 className="text-base font-bold text-white flex items-center gap-2">
            <Cpu className="w-4 h-4 text-emerald-400" /> Active AI Provider
          </h3>
          <select className="w-full p-2.5 bg-gray-900 border border-gray-800 rounded-xl text-white text-xs">
            <option value="stub">Stub AI Provider (Offline Dev)</option>
            <option value="gemini">Google Gemini 2.0 Flash / 2.5 Pro</option>
            <option value="openai">OpenAI GPT-4o</option>
            <option value="claude">Anthropic Claude 3.5 Sonnet</option>
          </select>
        </div>
      </div>
    </div>
  );
}
