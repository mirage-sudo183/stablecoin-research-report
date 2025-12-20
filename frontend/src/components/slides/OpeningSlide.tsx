"use client";

import SlideShell from "../SlideShell";
import SwipeCue from "../SwipeCue";

export default function OpeningSlide() {
  return (
    <SlideShell bg="gradient" className="justify-center items-center text-center">
      <div className="flex-1 flex flex-col justify-center items-center">
        <p className="text-emerald-400 text-sm font-semibold tracking-widest uppercase mb-4">
          2025
        </p>
        <h1 className="text-[clamp(2.5rem,10vw,5rem)] font-black leading-[0.9] mb-4">
          Stablecoin
          <br />
          <span className="text-emerald-400">Wrapped</span>
        </h1>
        <p className="text-white/60 text-base max-w-[20ch] leading-snug">
          The year in digital dollars
        </p>
      </div>
      
      <div className="pb-8">
        <SwipeCue direction="up" text="Swipe up" />
      </div>
    </SlideShell>
  );
}

