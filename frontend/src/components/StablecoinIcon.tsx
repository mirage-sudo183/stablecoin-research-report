"use client";

import Image from "next/image";
import { stablecoinColors } from "@/data/stablecoinData";

interface StablecoinIconProps {
  symbol: string;
  size?: "sm" | "md" | "lg";
  className?: string;
}

// Logo URLs for major stablecoins (CoinGecko, CoinMarketCap, DeFiLlama)
const stablecoinLogos: Record<string, string> = {
  USDT: "https://assets.coingecko.com/coins/images/325/small/Tether.png",
  USDC: "https://assets.coingecko.com/coins/images/6319/small/usdc.png",
  DAI: "https://assets.coingecko.com/coins/images/9956/small/Badge_Dai.png",
  USDe: "https://assets.coingecko.com/coins/images/33613/small/USDE.png",
  FRAX: "https://assets.coingecko.com/coins/images/13422/small/FRAX_icon.png",
  BUSD: "https://assets.coingecko.com/coins/images/9576/small/BUSD.png",
  USDS: "https://assets.coingecko.com/coins/images/39926/small/usds.webp",
  PYUSD: "https://s2.coinmarketcap.com/static/img/coins/64x64/27772.png",
  TUSD: "https://assets.coingecko.com/coins/images/3449/small/tusd.png",
  FDUSD: "https://assets.coingecko.com/coins/images/31079/small/firstmark.png",
  // CoinMarketCap icons for newer stablecoins
  USD1: "https://s2.coinmarketcap.com/static/img/coins/64x64/36148.png",
  USDf: "https://s2.coinmarketcap.com/static/img/coins/64x64/35721.png",
  USYC: "https://s2.coinmarketcap.com/static/img/coins/64x64/28558.png",
  RLUSD: "https://s2.coinmarketcap.com/static/img/coins/64x64/34387.png",
};

const sizeMap = {
  sm: 24,
  md: 32,
  lg: 40,
};

const sizeClasses = {
  sm: "w-6 h-6",
  md: "w-8 h-8",
  lg: "w-10 h-10",
};

export default function StablecoinIcon({ symbol, size = "md", className = "" }: StablecoinIconProps) {
  const bgColor = stablecoinColors[symbol] || "#6B7280";
  const logoUrl = stablecoinLogos[symbol];
  const pixelSize = sizeMap[size];

  if (logoUrl) {
    return (
      <div className={`${sizeClasses[size]} rounded-full overflow-hidden flex-shrink-0 ${className}`}>
        <Image
          src={logoUrl}
          alt={`${symbol} logo`}
          width={pixelSize}
          height={pixelSize}
          className="w-full h-full object-cover"
          unoptimized
        />
      </div>
    );
  }

  // Fallback for coins without logo
  return (
    <div
      className={`rounded-full flex items-center justify-center text-white font-bold text-xs flex-shrink-0 ${sizeClasses[size]} ${className}`}
      style={{ backgroundColor: bgColor }}
    >
      {symbol.slice(0, 2)}
    </div>
  );
}
