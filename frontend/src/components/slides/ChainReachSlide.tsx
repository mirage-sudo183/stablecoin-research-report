"use client";

import SlideShell from "../SlideShell";
import StablecoinIcon from "../StablecoinIcon";
import { chainDistribution } from "@/data/stablecoinData";

export default function ChainReachSlide() {
  const topCoins = chainDistribution.slice(0, 6);

  return (
    <SlideShell bg="black" className="justify-start">
      <div className="mb-4">
        <p className="text-white/50 text-xs uppercase tracking-widest mb-1">Distribution</p>
        <h2 className="text-[clamp(1.5rem,6vw,2.5rem)] font-bold leading-tight">
          Chain Reach
        </h2>
      </div>

      {/* Highlight card */}
      <div className="card-mobile bg-gradient-to-br from-blue-500/20 to-emerald-500/20 mb-4">
        <div className="flex items-center gap-3 mb-2">
          <StablecoinIcon symbol="USDC" size="lg" />
          <p className="text-white/70 text-sm">Most distributed</p>
        </div>
        <div className="flex items-baseline gap-2">
          <span className="text-[clamp(2.5rem,10vw,4rem)] font-black text-white">122</span>
          <span className="text-white/50 text-sm">chains</span>
        </div>
        <p className="text-white/50 text-sm mt-1">USDC leads in multi-chain availability</p>
      </div>

      {/* Grid of chains */}
      <div className="grid grid-cols-2 gap-2 flex-1 overflow-y-auto scrollbar-hide">
        {topCoins.map((coin) => (
          <div
            key={coin.symbol}
            className="bg-white/5 rounded-xl p-4 flex flex-col"
          >
            <div className="flex items-center gap-2 mb-2">
              <StablecoinIcon symbol={coin.symbol} size="sm" />
              <span className="font-semibold text-white text-sm">{coin.symbol}</span>
            </div>
            <p className="text-2xl font-bold text-white">{coin.chains}</p>
            <p className="text-xs text-white/40">chains</p>
          </div>
        ))}
      </div>
    </SlideShell>
  );
}

