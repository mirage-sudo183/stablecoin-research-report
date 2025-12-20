"use client";

import { useState } from "react";
import SlideShell from "../SlideShell";
import StablecoinIcon from "../StablecoinIcon";
import { ytdGrowthData } from "@/data/stablecoinData";

export default function GrowthSlide() {
  const [showAll, setShowAll] = useState(false);
  
  const winners = ytdGrowthData.filter(c => c.growth > 0).sort((a, b) => b.growth - a.growth);
  const losers = ytdGrowthData.filter(c => c.growth < 0).sort((a, b) => a.growth - b.growth);
  
  const displayWinners = showAll ? winners : winners.slice(0, 3);
  const displayLosers = showAll ? losers : losers.slice(0, 2);

  return (
    <SlideShell bg="black" className="justify-start">
      <div className="mb-4">
        <p className="text-white/50 text-xs uppercase tracking-widest mb-1">YTD Performance</p>
        <h2 className="text-[clamp(1.5rem,6vw,2.5rem)] font-bold leading-tight">
          Winners &<br />Losers
        </h2>
      </div>

      <div className="flex-1 overflow-y-auto scrollbar-hide space-y-6">
        {/* Winners */}
        <div>
          <p className="text-emerald-400 text-xs uppercase tracking-wider mb-2 flex items-center gap-2">
            <span>↑</span> Winners
          </p>
          <div className="space-y-2">
            {displayWinners.map((coin) => (
              <div key={coin.symbol} className="flex items-center justify-between bg-emerald-500/10 rounded-xl p-3">
                <div className="flex items-center gap-3">
                  <StablecoinIcon symbol={coin.symbol} size="sm" />
                  <span className="font-medium text-white">{coin.symbol}</span>
                </div>
                <div className="text-right">
                  <p className="text-emerald-400 font-bold">+${coin.growth.toFixed(1)}B</p>
                  <p className="text-xs text-emerald-400/70">+{coin.growthPct.toFixed(0)}%</p>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Losers */}
        <div>
          <p className="text-red-400 text-xs uppercase tracking-wider mb-2 flex items-center gap-2">
            <span>↓</span> Losers
          </p>
          <div className="space-y-2">
            {displayLosers.map((coin) => (
              <div key={coin.symbol} className="flex items-center justify-between bg-red-500/10 rounded-xl p-3">
                <div className="flex items-center gap-3">
                  <StablecoinIcon symbol={coin.symbol} size="sm" />
                  <span className="font-medium text-white">{coin.symbol}</span>
                </div>
                <div className="text-right">
                  <p className="text-red-400 font-bold">${coin.growth.toFixed(1)}B</p>
                  <p className="text-xs text-red-400/70">{coin.growthPct.toFixed(0)}%</p>
                </div>
              </div>
            ))}
          </div>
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

