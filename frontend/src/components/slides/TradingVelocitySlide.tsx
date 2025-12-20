"use client";

import SlideShell from "../SlideShell";
import { dexVolumeData } from "@/data/stablecoinData";

export default function TradingVelocitySlide() {
  const topDexs = dexVolumeData.topDexs.slice(0, 5);

  return (
    <SlideShell bg="black" className="justify-start">
      <div className="mb-4">
        <p className="text-white/50 text-xs uppercase tracking-widest mb-1">DEX Activity</p>
        <h2 className="text-[clamp(1.5rem,6vw,2.5rem)] font-bold leading-tight">
          Trading Velocity
        </h2>
      </div>

      {/* Volume cards */}
      <div className="space-y-3 mb-4">
        <div className="card-mobile bg-white/5">
          <p className="text-white/50 text-xs uppercase tracking-wider mb-1">24h Volume</p>
          <p className="text-[clamp(2rem,8vw,3rem)] font-black text-white">
            ${dexVolumeData.volume24h.toFixed(2)}B
          </p>
        </div>
        <div className="card-mobile bg-white/5">
          <p className="text-white/50 text-xs uppercase tracking-wider mb-1">7d Volume</p>
          <p className="text-[clamp(1.5rem,6vw,2rem)] font-bold text-white/70">
            ${dexVolumeData.volume7d.toFixed(2)}B
          </p>
        </div>
      </div>

      {/* Top DEXs as swipeable chips */}
      <p className="text-white/50 text-xs uppercase tracking-wider mb-2">Top DEXs</p>
      <div className="scroll-x-snap -mx-5 px-5">
        {topDexs.map((dex, i) => (
          <div
            key={dex.name}
            className="w-[140px] bg-white/5 rounded-xl p-3 flex-shrink-0"
          >
            <p className="text-white/40 text-xs mb-1">#{i + 1}</p>
            <p className="font-semibold text-white text-sm truncate">{dex.name}</p>
            <p className="text-emerald-400 font-bold mt-1">${dex.volume24h.toFixed(2)}B</p>
          </div>
        ))}
      </div>
    </SlideShell>
  );
}

