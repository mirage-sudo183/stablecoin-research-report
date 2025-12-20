"use client";

import SlideShell from "../SlideShell";
import StablecoinIcon from "../StablecoinIcon";
import { ecosystemGrowth, fastestGrowingNew } from "@/data/stablecoinData";

export default function NewcomersSlide() {
  return (
    <SlideShell bg="gradient" className="justify-start">
      <div className="mb-4">
        <p className="text-white/50 text-xs uppercase tracking-widest mb-1">Ecosystem Growth</p>
        <h2 className="text-[clamp(1.5rem,6vw,2.5rem)] font-bold leading-tight">
          New Players
        </h2>
      </div>

      {/* Count growth */}
      <div className="card-mobile bg-white/5 mb-4">
        <div className="flex justify-between items-center">
          <div>
            <p className="text-white/50 text-xs uppercase">Jan 1</p>
            <p className="text-2xl font-bold text-white">{ecosystemGrowth.stablecoinCountJan1}</p>
            <p className="text-xs text-white/40">stablecoins</p>
          </div>
          <div className="text-emerald-400 text-3xl">→</div>
          <div className="text-right">
            <p className="text-white/50 text-xs uppercase">Now</p>
            <p className="text-2xl font-bold text-emerald-400">{ecosystemGrowth.stablecoinCountNow}</p>
            <p className="text-xs text-white/40">stablecoins</p>
          </div>
        </div>
        <div className="mt-4 text-center">
          <span className="inline-block bg-emerald-500/20 text-emerald-400 px-3 py-1 rounded-full text-sm font-semibold">
            +{ecosystemGrowth.newStablecoinsThisYear} new this year
          </span>
        </div>
      </div>

      {/* Fastest growing newcomer */}
      <div className="card-mobile bg-gradient-to-br from-amber-500/20 to-orange-500/20 border border-amber-500/30">
        <div className="flex items-center gap-2 mb-3">
          <span className="text-amber-400 text-lg">🏆</span>
          <p className="text-amber-400 text-xs uppercase tracking-wider font-semibold">
            Fastest Growing Newcomer
          </p>
        </div>
        
        <div className="flex items-center gap-4 mb-3">
          <StablecoinIcon symbol={fastestGrowingNew.symbol} size="lg" />
          <div>
            <p className="font-bold text-white text-lg">{fastestGrowingNew.symbol}</p>
            <p className="text-white/60 text-sm">{fastestGrowingNew.name}</p>
          </div>
        </div>

        <div className="flex justify-between items-baseline mb-2">
          <p className="text-white/50 text-sm">Launched {fastestGrowingNew.launchMonth}</p>
          <p className="text-[clamp(1.5rem,6vw,2rem)] font-black text-amber-400">
            ${fastestGrowingNew.currentSupply}B
          </p>
        </div>

        <p className="text-amber-400/80 text-xs italic text-center">
          {fastestGrowingNew.highlight}
        </p>
      </div>

      <p className="text-white/40 text-xs text-center mt-auto pt-4">
        The stablecoin market is expanding rapidly with new entrants
      </p>
    </SlideShell>
  );
}

