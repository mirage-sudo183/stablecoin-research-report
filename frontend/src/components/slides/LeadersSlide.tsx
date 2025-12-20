"use client";

import { useState } from "react";
import SlideShell from "../SlideShell";
import StablecoinIcon from "../StablecoinIcon";
import { topStablecoins, stablecoinColors } from "@/data/stablecoinData";

export default function LeadersSlide() {
  const [showAll, setShowAll] = useState(false);
  const total = topStablecoins.reduce((sum, c) => sum + c.supply, 0);
  const displayCoins = showAll ? topStablecoins : topStablecoins.slice(0, 5);

  return (
    <SlideShell bg="black" className="justify-start">
      <div className="mb-4">
        <p className="text-white/50 text-xs uppercase tracking-widest mb-1">Market Leaders</p>
        <h2 className="text-[clamp(1.5rem,6vw,2.5rem)] font-bold leading-tight">
          Top Stablecoins
        </h2>
      </div>

      <div className="flex-1 overflow-y-auto scrollbar-hide">
        <div className="flex flex-col gap-2">
          {displayCoins.map((coin, i) => {
            const share = (coin.supply / total) * 100;
            return (
              <div
                key={coin.symbol}
                className="relative overflow-hidden rounded-xl bg-white/5 p-4"
              >
                {/* Background bar */}
                <div
                  className="absolute inset-y-0 left-0 opacity-20"
                  style={{
                    width: `${share}%`,
                    backgroundColor: stablecoinColors[coin.symbol],
                  }}
                />
                
                <div className="relative flex items-center justify-between">
                  <div className="flex items-center gap-3">
                    <span className="text-white/40 text-sm w-5">{i + 1}</span>
                    <StablecoinIcon symbol={coin.symbol} size="md" />
                    <div>
                      <p className="font-semibold text-white">{coin.symbol}</p>
                      <p className="text-xs text-white/50">{coin.name}</p>
                    </div>
                  </div>
                  <div className="text-right">
                    <p className="font-bold text-white">
                      ${coin.supply >= 1 ? `${coin.supply.toFixed(1)}B` : `${(coin.supply * 1000).toFixed(0)}M`}
                    </p>
                    <p className="text-xs text-white/50">{share.toFixed(1)}%</p>
                  </div>
                </div>
              </div>
            );
          })}
        </div>

        {!showAll && topStablecoins.length > 5 && (
          <button
            onClick={() => setShowAll(true)}
            className="w-full mt-3 py-3 text-center text-white/50 text-sm tap-feedback"
          >
            View all {topStablecoins.length} →
          </button>
        )}
      </div>
    </SlideShell>
  );
}

