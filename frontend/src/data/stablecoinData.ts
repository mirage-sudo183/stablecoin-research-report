// Stablecoin data extracted from the analysis report
// Last updated: December 20, 2025

export const reportMeta = {
  snapshotDate: "December 20, 2025",
  dataSources: ["DeFiLlama", "CoinGecko"],
};

// Color palette for stablecoins
export const stablecoinColors: Record<string, string> = {
  USDT: "#26A17B",
  USDC: "#2775CA",
  USDS: "#F0B90B",
  USDe: "#9B59B6",
  DAI: "#F5AC37",
  PYUSD: "#003087",
  USD1: "#1E88E5",
  USDf: "#FF6B6B",
  USYC: "#2775CA",
  RLUSD: "#0085FF",
  TUSD: "#1B3F71",
  FRAX: "#000000",
  BUSD: "#F0B90B",
  FDUSD: "#E8B341",
};

// Hero statistics
export const heroStats = {
  totalSupply: 308.3, // Billions
  totalSupplyJan1: 205.95, // Billions
  ytdGrowth: 103.08, // Billions
  ytdGrowthPercent: "50.1",
  numberOfStablecoins: 317,
};

// Top 10 stablecoins by supply
export const topStablecoins = [
  { symbol: "USDT", name: "Tether", supply: 186.30, share: 60.4 },
  { symbol: "USDC", name: "USD Coin", supply: 77.09, share: 25.0 },
  { symbol: "USDS", name: "Sky Dollar", supply: 6.80, share: 2.2 },
  { symbol: "USDe", name: "Ethena USDe", supply: 6.44, share: 2.1 },
  { symbol: "DAI", name: "Dai", supply: 4.56, share: 1.5 },
  { symbol: "PYUSD", name: "PayPal USD", supply: 3.87, share: 1.3 },
  { symbol: "USD1", name: "World Liberty Financial USD", supply: 2.78, share: 0.9 },
  { symbol: "USDf", name: "Falcon USD", supply: 2.11, share: 0.7 },
  { symbol: "USYC", name: "Circle USYC", supply: 1.41, share: 0.5 },
  { symbol: "RLUSD", name: "Ripple USD", supply: 1.36, share: 0.4 },
];

// YTD growth data
export const ytdGrowthData = [
  { symbol: "USDT", startSupply: 137.75, currentSupply: 186.37, growth: 48.62, growthPct: 35.3 },
  { symbol: "USDC", startSupply: 43.94, currentSupply: 77.12, growth: 33.18, growthPct: 75.5 },
  { symbol: "USDe", startSupply: 5.88, currentSupply: 6.44, growth: 0.56, growthPct: 9.6 },
  { symbol: "TUSD", startSupply: 4.38, currentSupply: 4.58, growth: 0.20, growthPct: 4.5 },
  { symbol: "FRAX", startSupply: 0.32, currentSupply: 0.22, growth: -0.10, growthPct: -32.1 },
];

// Market share changes
export const marketShareData = {
  changes: [
    { symbol: "USDC", jan1Share: 22.85, currentShare: 28.07, change: 5.22 },
    { symbol: "USDT", jan1Share: 71.64, currentShare: 67.83, change: -3.80 },
    { symbol: "USDe", jan1Share: 3.06, currentShare: 2.34, change: -0.71 },
  ],
};

// DeFi TVL data
export const defiTvlData = {
  totalTvl: 18.62, // Billions
  poolCount: 4027,
  topProtocols: [
    { name: "Aave V3", tvl: 4.38, share: 23.5 },
    { name: "Maple", tvl: 4.28, share: 23.0 },
    { name: "Curve DEX", tvl: 1.54, share: 8.3 },
    { name: "Uniswap V3", tvl: 1.05, share: 5.6 },
    { name: "Raydium AMM", tvl: 0.80, share: 4.3 },
    { name: "Fluid Lending", tvl: 0.66, share: 3.6 },
    { name: "Kamino Lend", tvl: 0.55, share: 3.0 },
    { name: "Fluid DEX", tvl: 0.49, share: 2.6 },
    { name: "Convex Finance", tvl: 0.41, share: 2.2 },
    { name: "Spark Lend", tvl: 0.34, share: 1.9 },
  ],
};

// Chain distribution
export const chainDistribution = [
  { symbol: "USDC", name: "USD Coin", chains: 122, supply: 77.09 },
  { symbol: "USDT", name: "Tether", chains: 104, supply: 186.30 },
  { symbol: "DAI", name: "Dai", chains: 49, supply: 4.56 },
  { symbol: "BUSD", name: "Binance USD", chains: 33, supply: 0.055 },
  { symbol: "USDe", name: "Ethena USDe", chains: 23, supply: 6.44 },
  { symbol: "FRAX", name: "Frax", chains: 22, supply: 0.213 },
];

// DEX volume data
export const dexVolumeData = {
  volume24h: 11.77, // Billions
  volume7d: 73.83, // Billions
  topDexs: [
    { name: "Uniswap V3", volume24h: 1.44, volume7d: 9.18 },
    { name: "PancakeSwap V3", volume24h: 1.42, volume7d: 8.89 },
    { name: "HumidiFi", volume24h: 1.11, volume7d: 7.39 },
    { name: "Uniswap V4", volume24h: 0.99, volume7d: 4.41 },
    { name: "PancakeSwap Infinity", volume24h: 0.68, volume7d: 4.92 },
    { name: "PumpSwap", volume24h: 0.52, volume7d: 3.45 },
    { name: "Aerodrome", volume24h: 0.50, volume7d: 2.97 },
    { name: "Curve DEX", volume24h: 0.41, volume7d: 2.64 },
    { name: "Fluid DEX", volume24h: 0.35, volume7d: 1.98 },
    { name: "Meteora", volume24h: 0.28, volume7d: 0.86 },
  ],
};

// CEX data
export const cexData = {
  totalReserves: "60.0", // Billions (approximate)
  marketShare: [
    { symbol: "USDT", share: 75.8, color: "#26A17B" },
    { symbol: "USDC", share: 20.0, color: "#2775CA" },
    { symbol: "Other", share: 4.2, color: "#6B7280" },
  ],
  exchangeReserves: [
    { name: "Binance", reserves: "44.2", share: 67 },
    { name: "OKX", reserves: "9.0", share: 13.5 },
    { name: "Bybit", reserves: "4.2", share: 6.2 },
    { name: "Coinbase", reserves: "2.6", share: 4 },
  ],
};

// Stablecoin ecosystem growth
export const ecosystemGrowth = {
  stablecoinCountJan1: 248,
  stablecoinCountNow: 317,
  newStablecoinsThisYear: 69,
  growthPercent: 27.8,
};

// New stablecoins launched in 2025 (sorted by current supply)
export const newStablecoins2025 = [
  { 
    symbol: "USD1", 
    name: "World Liberty Financial USD", 
    issuer: "World Liberty Financial",
    launchMonth: "March 2025",
    currentSupply: 2.78, // Billions
    description: "Trump-backed stablecoin"
  },
  { 
    symbol: "USDf", 
    name: "Falcon USD", 
    issuer: "Falcon Finance",
    launchMonth: "February 2025",
    currentSupply: 2.11,
    description: "Institutional stablecoin"
  },
  { 
    symbol: "RLUSD", 
    name: "Ripple USD", 
    issuer: "Ripple",
    launchMonth: "December 2024",
    currentSupply: 1.36,
    description: "Ripple's regulated stablecoin"
  },
  { 
    symbol: "USDS", 
    name: "Sky Dollar", 
    issuer: "Sky (formerly MakerDAO)",
    launchMonth: "September 2024",
    currentSupply: 6.80,
    description: "MakerDAO's rebranded stablecoin"
  },
  { 
    symbol: "USYC", 
    name: "Hashnote USYC", 
    issuer: "Hashnote",
    launchMonth: "2024",
    currentSupply: 1.41,
    description: "Yield-bearing stablecoin"
  },
];

// Fastest growing new stablecoin this year
export const fastestGrowingNew = {
  symbol: "USD1",
  name: "World Liberty Financial USD",
  growthSinceJan: 2.78, // Started from 0
  currentSupply: 2.78,
  launchMonth: "March 2025",
  highlight: "Fastest 0 → $2.7B in crypto history",
};

// Total market cap of 2025 stablecoins
export const newStablecoinsTotalMcap = {
  total: 14.46, // Billions (sum of new stablecoins)
  percentOfMarket: 4.7,
  count: 69,
};
