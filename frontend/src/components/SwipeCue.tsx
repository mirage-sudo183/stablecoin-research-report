"use client";

interface SwipeCueProps {
  direction?: "up" | "down";
  text?: string;
}

export default function SwipeCue({ direction = "up", text = "Swipe" }: SwipeCueProps) {
  return (
    <div className="flex flex-col items-center gap-2 animate-bounce-subtle">
      {direction === "down" && (
        <svg className="w-5 h-5 text-white/60" fill="none" viewBox="0 0 24 24" stroke="currentColor">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 9l-7 7-7-7" />
        </svg>
      )}
      <span className="text-xs text-white/50 uppercase tracking-wider">{text}</span>
      {direction === "up" && (
        <svg className="w-5 h-5 text-white/60" fill="none" viewBox="0 0 24 24" stroke="currentColor">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 15l7-7 7 7" />
        </svg>
      )}
    </div>
  );
}

