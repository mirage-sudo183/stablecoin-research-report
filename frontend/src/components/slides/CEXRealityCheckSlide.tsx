"use client";

import { useState } from "react";
import SlideShell from "../SlideShell";
import { cexData, stablecoinColors } from "@/data/stablecoinData";

export default function CEXRealityCheckSlide() {
  const [showAll, setShowAll] = useState(false);
  const displayExchanges = showAll ? cexData.exchangeReserves : cexData.exchangeReserves.slice(0, 3);

  return (
    <SlideShell bg="gradient" className="justify-start">
      <div className="mb-4">
        <p className="text-white/50 text-xs uppercase tracking-widest mb-1">CEX Dominance</p>
        <h2 className="text-[clamp(1.5rem,6vw,2.5rem)] font-bold leading-tight">
          Reality Check
        </h2>
      </div>

      {/* Market share stacked bar */}
      <div className="card-mobile bg-white/5 mb-4">
        <p className="text-white/50 text-xs uppercase tracking-wider mb-3">CEX Trading Share</p>
        <div className="flex h-10 rounded-full overflow-hidden">
          {cexData.marketShare.map((item) => (
            <div
              key={item.symbol}
              className="flex items-center justify-center"
              style={{
                width: `${item.share}%`,
                backgroundColor: stablecoinColors[item.symbol] || item.color,
              }}
            >
              {/* Only show text inside if segment is wide enough */}
              {item.share >= 15 && (
                <span className="text-white text-xs font-bold">{item.share}%</span>
              )}
            </div>
          ))}
        </div>
        {/* Legend with percentages */}
        <div className="flex justify-center gap-4 mt-3">
          {cexData.marketShare.map((item) => (
            <div key={item.symbol} className="flex items-center gap-1">
              <div
                className="w-2 h-2 rounded-full"
                style={{ backgroundColor: stablecoinColors[item.symbol] || item.color }}
              />
              <span className="text-white/60 text-xs">{item.symbol} {item.share}%</span>
            </div>
          ))}
        </div>
      </div>

      {/* Exchange reserves */}
      <div>
        <p className="text-white/50 text-xs uppercase tracking-wider mb-2">
          Exchange Reserves • ${cexData.totalReserves}B total
        </p>
        <div className="space-y-2">
          {displayExchanges.map((ex) => (
            <div key={ex.name} className="bg-white/5 rounded-xl p-4">
              <div className="flex justify-between items-center mb-2">
                <span className="font-semibold text-white">{ex.name}</span>
                <span className="text-emerald-400 font-bold">${ex.reserves}B</span>
              </div>
              <div className="h-2 bg-white/10 rounded-full overflow-hidden">
                <div
                  className="h-full bg-emerald-400 rounded-full"
                  style={{ width: `${ex.share}%` }}
                />
              </div>
              <p className="text-right text-xs text-white/40 mt-1">{ex.share}%</p>
            </div>
          ))}
        </div>

        {!showAll && cexData.exchangeReserves.length > 3 && (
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

