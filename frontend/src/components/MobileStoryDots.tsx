"use client";

interface MobileStoryDotsProps {
  totalSlides: number;
  activeSlide: number;
  onDotClick?: (index: number) => void;
}

export default function MobileStoryDots({ totalSlides, activeSlide, onDotClick }: MobileStoryDotsProps) {
  return (
    <div className="fixed top-0 left-0 right-0 z-50 pt-safe">
      <div className="flex gap-1 px-3 py-3">
        {Array.from({ length: totalSlides }).map((_, i) => (
          <button
            key={i}
            onClick={() => onDotClick?.(i)}
            className={`story-dot flex-1 touch-target ${
              i === activeSlide ? "story-dot-active" : "story-dot-inactive"
            } ${i < activeSlide ? "bg-white/60" : ""}`}
            aria-label={`Go to slide ${i + 1}`}
          />
        ))}
      </div>
    </div>
  );
}

