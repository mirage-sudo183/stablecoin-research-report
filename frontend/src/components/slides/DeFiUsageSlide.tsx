"use client";

import { useState } from "react";
import SlideShell from "../SlideShell";
import { defiTvlData, heroStats } from "@/data/stablecoinData";

export default function DeFiUsageSlide() {
  const [showAll, setShowAll] = useState(false);
  const displayProtocols = showAll ? defiTvlData.topProtocols : defiTvlData.topProtocols.slice(0, 5);
  const defiPercent = ((defiTvlData.totalTvl / heroStats.totalSupply) * 100).toFixed(1);

  return (
    <SlideShell bg="black" className="justify-start">
      <div className="mb-4">
        <p className="text-white/50 text-xs uppercase tracking-widest mb-1">DeFi Usage</p>
        <h2 className="text-[clamp(1.5rem,6vw,2.5rem)] font-bold leading-tight">
          Where It&apos;s Parked
        </h2>
      </div>

      {/* Big callout */}
      <div className="card-mobile bg-emerald-500/20 mb-4">
        <p className="text-emerald-400/70 text-xs uppercase tracking-wider mb-1">Stablecoin DeFi TVL</p>
        <p className="text-[clamp(2rem,8vw,3rem)] font-black text-emerald-400">
          ${defiTvlData.totalTvl.toFixed(1)}B
        </p>
        <p className="text-white/50 text-sm mt-2">
          {defiTvlData.poolCount.toLocaleString()} pools • {defiPercent}% of supply
        </p>
      </div>

      {/* Comparison */}
      <div className="bg-white/5 rounded-xl p-4 mb-4">
        <div className="flex justify-between text-xs text-white/50 mb-2">
          <span>In DeFi</span>
          <span>Total Supply</span>
        </div>
        <div className="h-3 bg-white/10 rounded-full overflow-hidden">
          <div 
            className="h-full bg-emerald-400 rounded-full"
            style={{ width: `${(defiTvlData.totalTvl / heroStats.totalSupply) * 100}%` }}
          />
        </div>
      </div>

      {/* Top protocols */}
      <div className="flex-1 overflow-y-auto scrollbar-hide">
        <p className="text-white/50 text-xs uppercase tracking-wider mb-2">Top Protocols</p>
        <div className="space-y-2">
          {displayProtocols.map((protocol, i) => (
            <div key={protocol.name} className="flex items-center justify-between bg-white/5 rounded-lg p-3">
              <div className="flex items-center gap-3">
                <span className="text-white/30 text-sm w-4">{i + 1}</span>
                <span className="font-medium text-white text-sm">{protocol.name}</span>
              </div>
              <span className="text-white/70 text-sm">${protocol.tvl.toFixed(2)}B</span>
            </div>
          ))}
        </div>

        {!showAll && (
          <button
            onClick={() => setShowAll(true)}
            className="w-full py-3 text-center text-white/50 text-sm tap-feedback"
          >
            View all →
          </button>
        )}
      </div>
    </SlideShell>
  );
}

