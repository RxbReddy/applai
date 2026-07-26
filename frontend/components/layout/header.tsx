'use client';

import { Bell, User } from 'lucide-react';

export function Header() {
  return (
    <header className="h-16 border-b border-border bg-surface px-8 flex items-center justify-between sticky top-0 z-10 backdrop-blur-md bg-opacity-80">
      <div>
        <h2 className="text-sm font-medium text-gray-400">Workspace</h2>
        <p className="text-base font-semibold text-white">Principal Engineer Copilot</p>
      </div>

      <div className="flex items-center gap-4">
        <button className="p-2 rounded-lg bg-gray-800/60 border border-gray-700 text-gray-300 hover:text-white transition">
          <Bell className="w-4 h-4" />
        </button>

        <div className="flex items-center gap-3 pl-4 border-l border-border">
          <div className="w-8 h-8 rounded-full bg-indigo-600/30 border border-indigo-500/50 flex items-center justify-center text-indigo-300 font-semibold text-xs">
            PE
          </div>
          <div className="hidden md:block">
            <p className="text-xs font-semibold text-white">Principal Engineer</p>
            <p className="text-[10px] text-gray-400">developer@applai.local</p>
          </div>
        </div>
      </div>
    </header>
  );
}
