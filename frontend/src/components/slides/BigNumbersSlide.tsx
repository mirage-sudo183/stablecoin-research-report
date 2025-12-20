"use client";

import SlideShell from "../SlideShell";
import { heroStats } from "@/data/stablecoinData";

function StatCard({ label, value, subvalue, accent = false }: { label: string; value: string; subvalue?: string; accent?: boolean }) {
  return (
    <div className={`card-mobile ${accent ? "bg-emerald-500/20" : "bg-white/5"}`}>
      <p className="text-white/50 text-xs uppercase tracking-wider mb-2">{label}</p>
      <p className={`text-[clamp(2rem,8vw,3.5rem)] font-black leading-none ${accent ? "text-emerald-400" : "text-white"}`}>
        {value}
      </p>
      {subvalue && <p className="text-emerald-400 text-sm font-semibold mt-2">{subvalue}</p>}
    </div>
  );
}

export default function BigNumbersSlide() {
  return (
    <SlideShell bg="black" className="justify-center">
      <div className="mb-6">
        <p className="text-white/50 text-xs uppercase tracking-widest">Total Supply</p>
      </div>

      <div className="flex flex-col gap-3">
        <StatCard
          label="Total Stablecoins"
          value={`$${heroStats.totalSupply.toFixed(0)}B`}
          subvalue={`+$${heroStats.ytdGrowth.toFixed(0)}B this year`}
          accent
        />
        <StatCard
          label="YTD Growth"
          value={`+${heroStats.ytdGrowthPercent}%`}
        />
        <StatCard
          label="Active Stablecoins"
          value={heroStats.numberOfStablecoins.toString()}
        />
      </div>

      <p className="text-white/40 text-xs text-center mt-auto pt-6 italic max-w-[28ch] mx-auto">
        &ldquo;2025: stablecoins grew like infrastructure, not a trade.&rdquo;
      </p>
    </SlideShell>
  );
}

