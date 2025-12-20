"use client";

import { useState, useEffect } from "react";
import Image from "next/image";
import SlideShell from "../SlideShell";
import { reportMeta } from "@/data/stablecoinData";

const SHARE_TEXT = "Check out the 2025 Stablecoin Wrapped - $309B market, +50% YTD growth 📈";
const SHARE_HASHTAGS = "stablecoins,crypto,DeFi";

export default function ClosingSlide() {
  const [showMethodology, setShowMethodology] = useState(false);
  const [shareCount, setShareCount] = useState(0);
  const [copied, setCopied] = useState(false);

  // Load share count from localStorage (replace with API call for real tracking)
  useEffect(() => {
    const stored = localStorage.getItem("stablecoin-wrapped-shares");
    if (stored) setShareCount(parseInt(stored, 10));
  }, []);

  const trackShare = () => {
    const newCount = shareCount + 1;
    setShareCount(newCount);
    localStorage.setItem("stablecoin-wrapped-shares", newCount.toString());
    // TODO: Call API to track share globally
    // fetch('/api/track-share', { method: 'POST' });
  };

  const shareOnX = () => {
    trackShare();
    const url = encodeURIComponent(window.location.href);
    const text = encodeURIComponent(SHARE_TEXT);
    window.open(
      `https://twitter.com/intent/tweet?text=${text}&url=${url}&hashtags=${SHARE_HASHTAGS}`,
      "_blank"
    );
  };

  const copyLink = async () => {
    trackShare();
    await navigator.clipboard.writeText(window.location.href);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  const nativeShare = async () => {
    if (navigator.share) {
      trackShare();
      await navigator.share({
        title: "Stablecoin Wrapped 2025",
        text: SHARE_TEXT,
        url: window.location.href,
      });
    }
  };

  return (
    <SlideShell bg="black" className="justify-center items-center text-center">
      <div className="flex-1 flex flex-col justify-center items-center">
        <p className="text-emerald-400 text-xs uppercase tracking-widest mb-4">Year in Review</p>
        
        <h2 className="text-[clamp(1.75rem,7vw,3rem)] font-black leading-tight mb-6 max-w-[18ch]">
          $309B market.
          <br />
          <span className="text-emerald-400">+50% growth.</span>
          <br />
          One year.
        </h2>

        <p className="text-white/50 text-sm max-w-[28ch] mb-6">
          Stablecoins are becoming the backbone of digital finance.
        </p>

        {/* Share section */}
        <div className="w-full max-w-xs space-y-3">
          {/* Share on X button */}
          <button
            onClick={shareOnX}
            className="w-full bg-white text-black font-semibold py-3 px-6 rounded-full flex items-center justify-center gap-2 tap-feedback"
          >
            <svg className="w-5 h-5" viewBox="0 0 24 24" fill="currentColor">
              <path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/>
            </svg>
            Share on X
          </button>

          {/* Copy link button */}
          <button
            onClick={copyLink}
            className="w-full bg-white/10 text-white font-medium py-3 px-6 rounded-full flex items-center justify-center gap-2 tap-feedback"
          >
            {copied ? (
              <>
                <svg className="w-5 h-5 text-emerald-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                </svg>
                Copied!
              </>
            ) : (
              <>
                <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 16H6a2 2 0 01-2-2V6a2 2 0 012-2h8a2 2 0 012 2v2m-6 12h8a2 2 0 002-2v-8a2 2 0 00-2-2h-8a2 2 0 00-2 2v8a2 2 0 002 2z" />
                </svg>
                Copy Link
              </>
            )}
          </button>

          {/* Native share (mobile) */}
          {typeof navigator !== "undefined" && typeof navigator.share === "function" && (
            <button
              onClick={nativeShare}
              className="w-full bg-white/5 text-white/70 font-medium py-3 px-6 rounded-full flex items-center justify-center gap-2 tap-feedback"
            >
              <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8.684 13.342C8.886 12.938 9 12.482 9 12c0-.482-.114-.938-.316-1.342m0 2.684a3 3 0 110-2.684m0 2.684l6.632 3.316m-6.632-6l6.632-3.316m0 0a3 3 0 105.367-2.684 3 3 0 00-5.367 2.684zm0 9.316a3 3 0 105.368 2.684 3 3 0 00-5.368-2.684z" />
              </svg>
              More options...
            </button>
          )}

          {/* Share count */}
          {shareCount > 0 && (
            <p className="text-white/30 text-xs">
              🔗 Shared {shareCount} time{shareCount !== 1 ? "s" : ""}
            </p>
          )}
        </div>
      </div>

      {/* Footer */}
      <div className="mt-auto pt-4 space-y-4">
        {/* Built by */}
        <a
          href="https://x.com/mraltantutar"
          target="_blank"
          rel="noopener noreferrer"
          className="inline-flex items-center gap-2 bg-white/5 rounded-full px-4 py-2 tap-feedback"
        >
          <Image
            src="/mraltantutar.jpg"
            alt="@mraltantutar"
            width={24}
            height={24}
            className="rounded-full"
          />
          <span className="text-white/60 text-sm">Built by</span>
          <span className="text-white font-medium text-sm">@mraltantutar</span>
        </a>

        {/* Methodology toggle */}
        <button
          onClick={() => setShowMethodology(!showMethodology)}
          className="text-white/30 text-xs tap-feedback block mx-auto"
        >
          {showMethodology ? "Hide" : "View"} Methodology
        </button>

        {showMethodology && (
          <div className="p-4 bg-white/5 rounded-xl text-left">
            <p className="text-white/50 text-xs mb-2">
              <strong>Data Sources:</strong> {reportMeta.dataSources.join(", ")}
            </p>
            <p className="text-white/50 text-xs mb-2">
              <strong>Snapshot:</strong> {reportMeta.snapshotDate}
            </p>
            <p className="text-white/40 text-xs">
              Generated from live API data. Supply = total circulating across all chains.
            </p>
          </div>
        )}
      </div>
    </SlideShell>
  );
}

