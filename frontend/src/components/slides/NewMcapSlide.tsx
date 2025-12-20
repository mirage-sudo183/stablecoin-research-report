"use client";

import SlideShell from "../SlideShell";
import StablecoinIcon from "../StablecoinIcon";
import { newStablecoins2025, newStablecoinsTotalMcap } from "@/data/stablecoinData";

export default function NewMcapSlide() {
  return (
    <SlideShell bg="black" className="justify-start">
      <div className="mb-4">
        <p className="text-white/50 text-xs uppercase tracking-widest mb-1">New Entrants</p>
        <h2 className="text-[clamp(1.5rem,6vw,2.5rem)] font-bold leading-tight">
          2025 Stablecoins
        </h2>
      </div>

      {/* Total mcap of new stablecoins */}
      <div className="card-mobile bg-purple-500/20 mb-4">
        <p className="text-purple-400/70 text-xs uppercase tracking-wider mb-1">
          New Stablecoin Market Cap
        </p>
        <p className="text-[clamp(2rem,8vw,3rem)] font-black text-purple-400">
          ${newStablecoinsTotalMcap.total}B
        </p>
        <p className="text-white/50 text-sm mt-1">
          {newStablecoinsTotalMcap.percentOfMarket}% of total market
        </p>
      </div>

      {/* List of new stablecoins */}
      <div className="flex-1 overflow-y-auto scrollbar-hide">
        <p className="text-white/50 text-xs uppercase tracking-wider mb-2">Recently Launched</p>
        <div className="space-y-2">
          {newStablecoins2025.map((coin, i) => (
            <div 
              key={coin.symbol} 
              className="bg-white/5 rounded-xl p-3 flex items-center gap-3"
            >
              <div className="flex items-center justify-center w-6 text-white/30 text-sm">
                {i + 1}
              </div>
              <StablecoinIcon symbol={coin.symbol} size="md" />
              <div className="flex-1 min-w-0">
                <div className="flex items-center gap-2">
                  <p className="font-semibold text-white">{coin.symbol}</p>
                  <span className="text-xs text-white/40 truncate">{coin.issuer}</span>
                </div>
                <p className="text-xs text-white/50 truncate">{coin.description}</p>
              </div>
              <div className="text-right">
                <p className="font-bold text-white">
                  ${coin.currentSupply >= 1 ? `${coin.currentSupply.toFixed(2)}B` : `${(coin.currentSupply * 1000).toFixed(0)}M`}
                </p>
                <p className="text-xs text-white/40">{coin.launchMonth}</p>
              </div>
            </div>
          ))}
        </div>
      </div>

      <p className="text-white/40 text-xs text-center mt-4">
        Traditional finance players entering the stablecoin market
      </p>
    </SlideShell>
  );
}

