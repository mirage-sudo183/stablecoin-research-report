"use client";

interface MobileStoryDotsProps {
  totalSlides: number;
  activeSlide: number;
  onDotClick?: (index: number) => void;
}

export default function MobileStoryDots({ totalSlides, activeSlide, onDotClick }: MobileStoryDotsProps) {
  return (
    <div className="fixed top-0 left-0 right-0 z-50 pt-safe pointer-events-none">
      <div className="flex gap-0.5 px-4 py-2">
        {Array.from({ length: totalSlides }).map((_, i) => (
          <button
            key={i}
            onClick={() => onDotClick?.(i)}
            className={`flex-1 h-0.5 rounded-full transition-all duration-500 pointer-events-auto ${
              i === activeSlide 
                ? "bg-white/80" 
                : i < activeSlide 
                  ? "bg-white/40" 
                  : "bg-white/15"
            }`}
            aria-label={`Go to slide ${i + 1}`}
          />
        ))}
      </div>
    </div>
  );
}

