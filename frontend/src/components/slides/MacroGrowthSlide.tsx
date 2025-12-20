"use client";

import SlideShell from "../SlideShell";
import { heroStats, marketShareData } from "@/data/stablecoinData";

export default function MacroGrowthSlide() {
  return (
    <SlideShell bg="gradient" className="justify-center">
      <div className="mb-6">
        <p className="text-white/50 text-xs uppercase tracking-widest mb-1">Market Growth</p>
        <h2 className="text-[clamp(1.5rem,6vw,2.5rem)] font-bold leading-tight">
          The Power Shift
        </h2>
      </div>

      {/* Big trend card */}
      <div className="card-mobile bg-white/5 mb-4">
        <div className="flex items-start justify-between mb-4">
          <div>
            <p className="text-white/50 text-xs uppercase">Jan 1 → Now</p>
            <p className="text-3xl font-black text-white">${heroStats.totalSupplyJan1.toFixed(0)}B</p>
          </div>
          <div className="text-emerald-400 text-4xl">→</div>
          <div className="text-right">
            <p className="text-white/50 text-xs uppercase">Today</p>
            <p className="text-3xl font-black text-emerald-400">${heroStats.totalSupply.toFixed(0)}B</p>
          </div>
        </div>
        <div className="h-2 bg-white/10 rounded-full overflow-hidden">
          <div 
            className="h-full bg-emerald-400 rounded-full transition-all duration-1000"
            style={{ width: `${(heroStats.ytdGrowth / heroStats.totalSupply) * 100 + 50}%` }}
          />
        </div>
        <p className="text-center text-emerald-400 font-bold mt-3">+{heroStats.ytdGrowthPercent}% YTD</p>
      </div>

      {/* Market share shifts */}
      <div className="space-y-3">
        {marketShareData.changes.slice(0, 3).map((item) => (
          <div key={item.symbol} className="flex items-center justify-between bg-white/5 rounded-xl p-4">
            <span className="font-semibold text-white">{item.symbol}</span>
            <span className={`font-bold ${item.change >= 0 ? "text-emerald-400" : "text-red-400"}`}>
              {item.change >= 0 ? "+" : ""}{item.change.toFixed(2)}pp
            </span>
          </div>
        ))}
      </div>

      <p className="text-white/40 text-xs text-center mt-auto pt-4">
        USDC gained share while USDT&apos;s dominance decreased
      </p>
    </SlideShell>
  );
}

