"use client";

import { useEffect, useState, useRef, useCallback } from "react";
import MobileStoryDots from "@/components/MobileStoryDots";
import ShareButton from "@/components/ShareButton";
import ViewportHint from "@/components/ViewportHint";

// Slides
import OpeningSlide from "@/components/slides/OpeningSlide";
import BigNumbersSlide from "@/components/slides/BigNumbersSlide";
import LeadersSlide from "@/components/slides/LeadersSlide";
import GrowthSlide from "@/components/slides/GrowthSlide";
import NewcomersSlide from "@/components/slides/NewcomersSlide";
import NewMcapSlide from "@/components/slides/NewMcapSlide";
import MacroGrowthSlide from "@/components/slides/MacroGrowthSlide";
import DeFiUsageSlide from "@/components/slides/DeFiUsageSlide";
import ChainReachSlide from "@/components/slides/ChainReachSlide";
import TradingVelocitySlide from "@/components/slides/TradingVelocitySlide";
import CEXRealityCheckSlide from "@/components/slides/CEXRealityCheckSlide";
import ClosingSlide from "@/components/slides/ClosingSlide";

const SLIDES = [
  OpeningSlide,
  BigNumbersSlide,
  LeadersSlide,
  GrowthSlide,
  NewcomersSlide,
  NewMcapSlide,
  MacroGrowthSlide,
  DeFiUsageSlide,
  ChainReachSlide,
  TradingVelocitySlide,
  CEXRealityCheckSlide,
  ClosingSlide,
];

// Toggle for tap-to-advance navigation (disabled by default)
const ENABLE_TAP_NAVIGATION = false;

export default function Home() {
  const [activeSlide, setActiveSlide] = useState(0);
  const [isMobile, setIsMobile] = useState(false);
  const containerRef = useRef<HTMLDivElement>(null);

  // Detect mobile viewport
  useEffect(() => {
    const checkMobile = () => {
      setIsMobile(window.innerWidth < 768);
    };
    checkMobile();
    window.addEventListener("resize", checkMobile);
    return () => window.removeEventListener("resize", checkMobile);
  }, []);

  // Track active slide on scroll
  useEffect(() => {
    const container = containerRef.current;
    if (!container) return;

    const handleScroll = () => {
      const scrollTop = container.scrollTop;
      const slideHeight = window.innerHeight;
      const newSlide = Math.round(scrollTop / slideHeight);
      setActiveSlide(Math.min(newSlide, SLIDES.length - 1));
    };

    container.addEventListener("scroll", handleScroll, { passive: true });
    return () => container.removeEventListener("scroll", handleScroll);
  }, []);

  // Navigate to slide
  const goToSlide = useCallback((index: number) => {
    const container = containerRef.current;
    if (!container) return;
    
    container.scrollTo({
      top: index * window.innerHeight,
      behavior: "smooth",
    });
  }, []);

  // Tap navigation (optional)
  const handleTapNavigation = useCallback((e: React.MouseEvent) => {
    if (!ENABLE_TAP_NAVIGATION || !isMobile) return;

    const clickY = e.clientY;
    const windowHeight = window.innerHeight;
    
    // Top 20% = previous, bottom 20% = next
    if (clickY < windowHeight * 0.2 && activeSlide > 0) {
      goToSlide(activeSlide - 1);
    } else if (clickY > windowHeight * 0.8 && activeSlide < SLIDES.length - 1) {
      goToSlide(activeSlide + 1);
    }
  }, [activeSlide, goToSlide, isMobile]);

  return (
    <>
      {/* Mobile story dots - only on mobile */}
      {isMobile && (
        <MobileStoryDots
          totalSlides={SLIDES.length}
          activeSlide={activeSlide}
          onDotClick={goToSlide}
        />
      )}

      {/* Desktop right-side rail - only on desktop */}
      {!isMobile && (
        <div className="fixed right-4 top-1/2 -translate-y-1/2 z-50 flex flex-col gap-1.5 opacity-40 hover:opacity-80 transition-opacity duration-300">
          {SLIDES.map((_, i) => (
            <button
              key={i}
              onClick={() => goToSlide(i)}
              className={`w-1 rounded-full transition-all duration-300 ${
                i === activeSlide ? "h-4 bg-white" : "h-2 bg-white/50 hover:bg-white/80"
              }`}
              aria-label={`Go to slide ${i + 1}`}
            />
          ))}
        </div>
      )}

      {/* Share button - mobile only */}
      <ShareButton />

      {/* Viewport hint - dev only */}
      <ViewportHint />

      {/* Main scroll container */}
      <div
        ref={containerRef}
        onClick={handleTapNavigation}
        className={`
          h-[100dvh] overflow-y-auto
          ${isMobile ? "snap-y-mandatory" : ""}
        `}
        style={{
          scrollSnapType: isMobile ? "y mandatory" : "none",
          overscrollBehavior: "none",
        }}
      >
        {SLIDES.map((SlideComponent, i) => (
          <SlideComponent key={i} />
        ))}
      </div>
    </>
  );
}
