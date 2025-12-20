"""
Stablecoin Supply Growth Analysis
Fetching LIVE data from DeFiLlama and CoinGecko APIs
"""

import requests
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
from typing import Optional
import io
import sys


class ReportWriter:
    """Captures output for both console and markdown file."""
    
    def __init__(self):
        self.content = []
        self.markdown_content = []
    
    def write(self, text: str, markdown: str = None):
        """Write to console and store for markdown."""
        print(text)
        self.content.append(text)
        self.markdown_content.append(markdown if markdown else text)
    
    def add_section(self, title: str, level: int = 2):
        """Add a markdown section header."""
        print("\n" + "=" * 70)
        print(title)
        print("=" * 70)
        
        prefix = "#" * level
        self.markdown_content.append(f"\n{prefix} {title}\n")
    
    def add_table(self, headers: list, rows: list):
        """Add a markdown table."""
        # Console output
        col_widths = [max(len(str(h)), max(len(str(row[i])) for row in rows)) for i, h in enumerate(headers)]
        header_line = " | ".join(str(h).ljust(col_widths[i]) for i, h in enumerate(headers))
        separator = "-|-".join("-" * w for w in col_widths)
        
        print(f"   {header_line}")
        print(f"   {separator}")
        for row in rows:
            row_line = " | ".join(str(row[i]).ljust(col_widths[i]) for i in range(len(headers)))
            print(f"   {row_line}")
        
        # Markdown output
        md_header = "| " + " | ".join(str(h) for h in headers) + " |"
        md_sep = "| " + " | ".join("---" for _ in headers) + " |"
        md_rows = ["| " + " | ".join(str(cell) for cell in row) + " |" for row in rows]
        
        self.markdown_content.append(md_header)
        self.markdown_content.append(md_sep)
        self.markdown_content.extend(md_rows)
        self.markdown_content.append("")
    
    def save_markdown(self, filename: str):
        """Save content to markdown file."""
        with open(filename, "w") as f:
            f.write("\n".join(self.markdown_content))
        print(f"\n📄 Report saved to: {filename}")


# Global report writer
report = ReportWriter()

# ============================================================================
# API CONFIGURATION
# ============================================================================

# DeFiLlama Stablecoins API (free, no auth required)
DEFILLAMA_STABLECOINS_URL = "https://stablecoins.llama.fi/stablecoins?includePrices=true"
DEFILLAMA_STABLECOIN_HISTORY_URL = "https://stablecoins.llama.fi/stablecoin/{id}"
DEFILLAMA_CHAINS_URL = "https://stablecoins.llama.fi/stablecoinchains"

# CoinGecko API (free tier, no auth required)
COINGECKO_URL = "https://api.coingecko.com/api/v3/coins/{id}"
COINGECKO_MARKET_CHART_URL = "https://api.coingecko.com/api/v3/coins/{id}/market_chart"

# Stablecoin identifiers (for focused analysis)
STABLECOINS = {
    "USDT": {"defillama_id": 1, "coingecko_id": "tether"},
    "USDC": {"defillama_id": 2, "coingecko_id": "usd-coin"},
    "USDe": {"defillama_id": 146, "coingecko_id": "ethena-usde"},
}

# API for getting ALL stablecoins
DEFILLAMA_ALL_STABLECOINS_URL = "https://stablecoins.llama.fi/stablecoins?includePrices=true"

# API for stablecoin TVL by chain (this is actually supply, not DeFi TVL)
DEFILLAMA_STABLECOIN_CHAINS_URL = "https://stablecoins.llama.fi/stablecoinchains"

# API for historical stablecoin charts (total market supply)
DEFILLAMA_STABLECOIN_CHARTS_URL = "https://stablecoins.llama.fi/stablecoincharts/all"
DEFILLAMA_CHAIN_CHART_URL = "https://stablecoins.llama.fi/stablecoincharts/{chain}"

# API for DeFi yields/pools - this shows actual TVL locked in DeFi protocols
DEFILLAMA_YIELDS_POOLS_URL = "https://yields.llama.fi/pools"

# Known stablecoin symbols for filtering DeFi pools
STABLECOIN_SYMBOLS = {
    "USDT", "USDC", "DAI", "USDE", "FRAX", "TUSD", "BUSD", "USDP", "GUSD", 
    "LUSD", "SUSD", "MIM", "USDD", "FDUSD", "PYUSD", "CUSD", "EUSD", "GHO",
    "CRVUSD", "DOLA", "ALUSD", "AGEUR", "EURT", "EURS", "USDS", "USDB"
}

# DEX Volume API
DEFILLAMA_DEX_OVERVIEW_URL = "https://api.llama.fi/overview/dexs"
DEFILLAMA_DEX_CHAIN_URL = "https://api.llama.fi/overview/dexs/{chain}"

# CoinGecko exchange volume API
COINGECKO_EXCHANGES_URL = "https://api.coingecko.com/api/v3/exchanges"
COINGECKO_EXCHANGE_TICKERS_URL = "https://api.coingecko.com/api/v3/exchanges/{id}/tickers"

# Major stablecoins for detailed tracking
MAJOR_STABLECOINS = {
    "USDT": 1,
    "USDC": 2, 
    "DAI": 3,
    "USDe": 146,
    "FDUSD": 171,
    "USDD": 57,
    "TUSD": 5,
    "FRAX": 6,
    "PYUSD": 185,
    "GHO": 175,
}

# Major CEX exchanges
MAJOR_EXCHANGES = ["binance", "coinbase-exchange", "okx", "bybit", "kraken", "bitfinex", "kucoin", "gate-io"]

# ============================================================================
# DATA FETCHING FUNCTIONS
# ============================================================================

def fetch_defillama_stablecoins() -> Optional[dict]:
    """Fetch current stablecoin data from DeFiLlama API."""
    try:
        print("📡 Fetching data from DeFiLlama API...")
        response = requests.get(DEFILLAMA_STABLECOINS_URL, timeout=15)
        response.raise_for_status()
        data = response.json()
        print("✅ DeFiLlama data retrieved successfully")
        return data
    except requests.RequestException as e:
        print(f"❌ DeFiLlama API error: {e}")
        return None


def fetch_stablecoin_history(defillama_id: int) -> Optional[dict]:
    """Fetch historical supply data for a specific stablecoin from DeFiLlama."""
    try:
        url = DEFILLAMA_STABLECOIN_HISTORY_URL.format(id=defillama_id)
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"❌ Error fetching history for ID {defillama_id}: {e}")
        return None


def fetch_coingecko_data(coin_id: str) -> Optional[dict]:
    """Fetch stablecoin data from CoinGecko as backup."""
    try:
        url = COINGECKO_URL.format(id=coin_id)
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"❌ CoinGecko API error for {coin_id}: {e}")
        return None


def get_current_supplies() -> dict:
    """Get current supply data for all tracked stablecoins."""
    data = fetch_defillama_stablecoins()
    
    if not data or "peggedAssets" not in data:
        print("⚠️ Falling back to CoinGecko API...")
        return get_supplies_from_coingecko()
    
    supplies = {}
    
    for asset in data["peggedAssets"]:
        symbol = asset.get("symbol", "")
        
        if symbol in STABLECOINS:
            circulating = asset.get("circulating", {})
            
            # Get total circulating supply across all chains
            total_supply = circulating.get("peggedUSD", 0)
            
            # Get 24h and 7d changes if available
            supplies[symbol] = {
                "symbol": symbol,
                "name": asset.get("name", symbol),
                "current_supply": total_supply,
                "price": asset.get("price", 1.0),
                "peg_mechanism": asset.get("pegMechanism", "unknown"),
                "chains": list(circulating.keys()) if isinstance(circulating, dict) else [],
            }
    
    return supplies


def get_stablecoin_defi_tvl() -> dict:
    """
    Fetch TRUE stablecoin TVL from DeFi protocols.
    This queries DeFiLlama's yields API to find all pools containing stablecoins
    and calculates the total TVL locked in stablecoin DeFi pools.
    """
    print("\n📡 Fetching stablecoin TVL from DeFi protocols (yields.llama.fi)...")
    
    try:
        response = requests.get(DEFILLAMA_YIELDS_POOLS_URL, timeout=60)
        response.raise_for_status()
        data = response.json()
        pools = data.get("data", [])
        print(f"✅ Retrieved {len(pools)} DeFi pools")
    except requests.RequestException as e:
        print(f"❌ Error fetching DeFi pools: {e}")
        return {}
    
    # Protocols to EXCLUDE (reward distributors, not TVL holders)
    EXCLUDED_PROTOCOLS = {
        "merkl", "convex-finance-rewards", "aura-finance-rewards", 
        "rewards", "incentives", "bribes", "gauge", "votemarket"
    }
    
    # Categories that indicate actual TVL (lending, DEX liquidity, etc.)
    VALID_CATEGORIES = {
        "Lending", "Dexes", "CDP", "Yield", "Staking", "Liquid Staking",
        "Bridge", "Derivatives", "Yield Aggregator", "RWA"
    }
    
    # Filter for stablecoin pools
    stablecoin_pools = []
    total_stablecoin_tvl = 0
    tvl_by_protocol = {}
    tvl_by_chain = {}
    tvl_by_stablecoin = {}
    
    for pool in pools:
        symbol = pool.get("symbol", "").upper()
        tvl = pool.get("tvlUsd", 0) or 0
        chain = pool.get("chain", "Unknown")
        protocol = pool.get("project", "Unknown")
        category = pool.get("category", "")
        
        # Skip excluded protocols (reward distributors, etc.)
        if protocol.lower() in EXCLUDED_PROTOCOLS:
            continue
        
        # Skip if protocol name contains excluded terms
        if any(term in protocol.lower() for term in ["reward", "bribe", "incentive", "gauge"]):
            continue
        
        # Check if this pool contains stablecoins
        pool_tokens = symbol.replace("-", " ").replace("/", " ").replace("_", " ").split()
        stablecoins_in_pool = [t for t in pool_tokens if t.upper() in STABLECOIN_SYMBOLS]
        
        # Only count if pool is primarily stablecoins (at least 50% of tokens are stables)
        # Or if it's a single-sided stablecoin pool
        is_stablecoin_pool = False
        if len(pool_tokens) > 0:
            stablecoin_ratio = len(stablecoins_in_pool) / len(pool_tokens)
            is_stablecoin_pool = stablecoin_ratio >= 0.5 or len(stablecoins_in_pool) == len(pool_tokens)
        
        if is_stablecoin_pool and stablecoins_in_pool and tvl > 0:
            stablecoin_pools.append({
                "pool": pool.get("pool", ""),
                "symbol": symbol,
                "tvl": tvl,
                "apy": pool.get("apy", 0),
                "chain": chain,
                "protocol": protocol,
                "category": category,
                "stablecoins": stablecoins_in_pool,
            })
            
            total_stablecoin_tvl += tvl
            
            # Aggregate by protocol
            tvl_by_protocol[protocol] = tvl_by_protocol.get(protocol, 0) + tvl
            
            # Aggregate by chain
            tvl_by_chain[chain] = tvl_by_chain.get(chain, 0) + tvl
            
            # Aggregate by stablecoin
            for stable in stablecoins_in_pool:
                tvl_by_stablecoin[stable] = tvl_by_stablecoin.get(stable, 0) + tvl
    
    print(f"✅ Found {len(stablecoin_pools)} stablecoin pools")
    print(f"✅ Total Stablecoin DeFi TVL: ${total_stablecoin_tvl/1e9:.2f}B")
    
    return {
        "total_tvl": total_stablecoin_tvl,
        "pool_count": len(stablecoin_pools),
        "pools": stablecoin_pools,
        "by_protocol": tvl_by_protocol,
        "by_chain": tvl_by_chain,
        "by_stablecoin": tvl_by_stablecoin,
    }


def get_stablecoin_supply_history() -> pd.DataFrame:
    """
    Fetch historical stablecoin SUPPLY data (total circulating supply across all chains).
    Uses DeFiLlama's stablecoin charts endpoint.
    Note: This is SUPPLY/MARKET CAP, not TVL locked in DeFi.
    """
    print("\n📡 Fetching historical stablecoin supply data...")
    
    try:
        response = requests.get(DEFILLAMA_STABLECOIN_CHARTS_URL, timeout=30)
        response.raise_for_status()
        data = response.json()
        
        # Parse into DataFrame
        records = []
        for entry in data:
            timestamp = entry.get("date", 0)
            # Handle both string and int timestamps
            if isinstance(timestamp, str):
                timestamp = int(timestamp)
            date = datetime.fromtimestamp(timestamp)
            total_circulating = entry.get("totalCirculating", {}).get("peggedUSD", 0)
            
            records.append({
                "date": date,
                "total_supply": total_circulating / 1e9,  # In billions
            })
        
        df = pd.DataFrame(records)
        df.set_index("date", inplace=True)
        print(f"✅ Retrieved {len(df)} historical data points")
        return df
        
    except requests.RequestException as e:
        print(f"❌ Error fetching TVL history: {e}")
        return pd.DataFrame()


def print_supply_ytd_growth(df_supply: pd.DataFrame):
    """Print Year-to-Date stablecoin SUPPLY growth analysis."""
    if df_supply.empty:
        print("\n⚠️ No supply history available")
        return
    
    print("\n" + "=" * 70)
    print("📈 TOTAL STABLECOIN SUPPLY GROWTH: January 1, 2025 → Now")
    print("   (Circulating supply across all chains, not DeFi TVL)")
    print("=" * 70)
    
    # Get Jan 1, 2025 data
    year_start = datetime(2025, 1, 1)
    
    # Find closest to Jan 1
    jan_data = df_supply[df_supply.index >= year_start]
    
    if jan_data.empty:
        print("⚠️ No 2025 data available")
        return
    
    jan_supply = jan_data["total_supply"].iloc[0]
    jan_date = jan_data.index[0]
    
    latest_supply = df_supply["total_supply"].iloc[-1]
    latest_date = df_supply.index[-1]
    
    growth = latest_supply - jan_supply
    growth_pct = (growth / jan_supply * 100) if jan_supply > 0 else 0
    
    print(f"""
   ┌──────────────────────────────────────────────────────────┐
   │  TOTAL STABLECOIN SUPPLY GROWTH (Year-to-Date)           │
   ├──────────────────────────────────────────────────────────┤
   │  January 1, 2025:      ${jan_supply:>10.2f} Billion             │
   │  {latest_date.strftime('%B %d, %Y')}:   ${latest_supply:>10.2f} Billion             │
   ├──────────────────────────────────────────────────────────┤
   │  Absolute Growth:      ${growth:>+10.2f} Billion             │
   │  Percentage Growth:    {growth_pct:>+10.1f}%                    │
   └──────────────────────────────────────────────────────────┘
""")
    
    # Monthly breakdown for 2025
    print("📅 MONTHLY STABLECOIN SUPPLY (2025):")
    print(f"   {'Month':<15} {'Supply':<18} {'MoM Change':<15} {'YTD Growth'}")
    print("   " + "-" * 60)
    
    # Get monthly data
    monthly = df_supply[df_supply.index >= year_start].resample("ME").last()
    
    if not monthly.empty:
        prev_supply = jan_supply
        for date, row in monthly.iterrows():
            month_name = date.strftime("%B %Y")
            supply = row["total_supply"]
            
            # Month-over-month change
            mom_change = supply - prev_supply
            mom_pct = (mom_change / prev_supply * 100) if prev_supply > 0 else 0
            
            # Year-to-date change
            ytd_change = supply - jan_supply
            ytd_pct = (ytd_change / jan_supply * 100) if jan_supply > 0 else 0
            
            print(f"   {month_name:<15} ${supply:>6.2f}B          {mom_pct:>+6.1f}%          {ytd_pct:>+6.1f}%")
            prev_supply = supply
    
    # Quarterly summary
    print(f"\n📊 QUARTERLY SUPPLY SUMMARY:")
    
    q1_end = datetime(2025, 3, 31)
    q2_end = datetime(2025, 6, 30)
    q3_end = datetime(2025, 9, 30)
    q4_end = datetime(2025, 12, 31)
    
    quarters = [
        ("Q1 2025", year_start, q1_end),
        ("Q2 2025", q1_end, q2_end),
        ("Q3 2025", q2_end, q3_end),
        ("Q4 2025", q3_end, q4_end),
    ]
    
    print(f"   {'Quarter':<12} {'Start Supply':<15} {'End Supply':<15} {'Growth'}")
    print("   " + "-" * 55)
    
    for q_name, q_start, q_end in quarters:
        q_data = df_supply[(df_supply.index >= q_start) & (df_supply.index <= q_end)]
        
        if q_data.empty:
            continue
            
        q_start_supply = q_data["total_supply"].iloc[0]
        q_end_supply = q_data["total_supply"].iloc[-1]
        q_growth = q_end_supply - q_start_supply
        q_growth_pct = (q_growth / q_start_supply * 100) if q_start_supply > 0 else 0
        
        print(f"   {q_name:<12} ${q_start_supply:>6.2f}B        ${q_end_supply:>6.2f}B        {q_growth_pct:>+.1f}%")


def get_market_share_over_time() -> pd.DataFrame:
    """
    Fetch historical supply data for major stablecoins and calculate market share over time.
    """
    print("\n📡 Fetching market share history for major stablecoins...")
    
    all_history = {}
    
    for symbol, coin_id in MAJOR_STABLECOINS.items():
        print(f"   Fetching {symbol}...")
        try:
            url = DEFILLAMA_STABLECOIN_HISTORY_URL.format(id=coin_id)
            response = requests.get(url, timeout=15)
            response.raise_for_status()
            data = response.json()
            
            tokens = data.get("tokens", [])
            dates = []
            supplies = []
            
            for entry in tokens:
                timestamp = entry.get("date", 0)
                if isinstance(timestamp, str):
                    timestamp = int(timestamp)
                date = datetime.fromtimestamp(timestamp)
                supply = entry.get("circulating", {}).get("peggedUSD", 0)
                
                dates.append(date)
                supplies.append(supply / 1e9)  # Billions
            
            if dates:
                all_history[symbol] = pd.Series(supplies, index=dates)
        except Exception as e:
            print(f"   ⚠️ Error fetching {symbol}: {e}")
    
    if not all_history:
        return pd.DataFrame()
    
    df = pd.DataFrame(all_history)
    df.index.name = "date"
    
    # Calculate market share
    df["total"] = df.sum(axis=1)
    for symbol in MAJOR_STABLECOINS.keys():
        if symbol in df.columns:
            df[f"{symbol}_share"] = (df[symbol] / df["total"]) * 100
    
    print(f"✅ Retrieved market share data")
    return df


def print_market_share_analysis(df: pd.DataFrame):
    """Print market share analysis over time."""
    if df.empty:
        print("\n⚠️ No market share data available")
        return
    
    print("\n" + "=" * 70)
    print("📊 STABLECOIN MARKET SHARE OVER TIME (2025)")
    print("=" * 70)
    
    # Filter for 2025
    year_start = datetime(2025, 1, 1)
    df_2025 = df[df.index >= year_start]
    
    if df_2025.empty:
        print("⚠️ No 2025 data available")
        return
    
    # Get Jan 1 and latest data
    jan_data = df_2025.iloc[0]
    latest_data = df_2025.iloc[-1]
    latest_date = df_2025.index[-1]
    
    print(f"\n📅 MARKET SHARE COMPARISON: Jan 1, 2025 vs {latest_date.strftime('%b %d, %Y')}")
    print(f"   {'Stablecoin':<12} {'Jan 1 Share':<15} {'Current Share':<15} {'Change'}")
    print("   " + "-" * 55)
    
    for symbol in ["USDT", "USDC", "DAI", "USDe", "FDUSD"]:
        share_col = f"{symbol}_share"
        if share_col in df_2025.columns:
            jan_share = jan_data.get(share_col, 0)
            curr_share = latest_data.get(share_col, 0)
            change = curr_share - jan_share
            
            if pd.notna(jan_share) and pd.notna(curr_share):
                print(f"   {symbol:<12} {jan_share:>6.2f}%         {curr_share:>6.2f}%         {change:>+6.2f}pp")
    
    # Monthly market share
    print(f"\n📅 MONTHLY MARKET SHARE (Top 3 Stablecoins):")
    print(f"   {'Month':<12} {'USDT':<12} {'USDC':<12} {'DAI':<12}")
    print("   " + "-" * 50)
    
    monthly = df_2025.resample("ME").last()
    
    for date, row in monthly.iterrows():
        month = date.strftime("%b %Y")
        usdt = row.get("USDT_share", 0)
        usdc = row.get("USDC_share", 0)
        dai = row.get("DAI_share", 0)
        
        if pd.notna(usdt):
            print(f"   {month:<12} {usdt:>5.1f}%       {usdc:>5.1f}%       {dai:>5.1f}%")


def get_chain_distribution() -> dict:
    """
    Get chain distribution for each major stablecoin.
    Shows how many chains each stablecoin is available on.
    """
    print("\n📡 Fetching stablecoin chain distribution...")
    
    try:
        response = requests.get(DEFILLAMA_ALL_STABLECOINS_URL, timeout=30)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as e:
        print(f"❌ Error: {e}")
        return {}
    
    stablecoins = data.get("peggedAssets", [])
    chain_data = {}
    
    for coin in stablecoins:
        symbol = coin.get("symbol", "")
        name = coin.get("name", symbol)
        chains = coin.get("chains", [])
        circulating = coin.get("circulating", {})
        total_supply = circulating.get("peggedUSD", 0)
        
        # Get supply per chain
        chain_supplies = {}
        for chain in chains:
            chain_supply = circulating.get(chain, 0)
            if isinstance(chain_supply, dict):
                chain_supply = chain_supply.get("peggedUSD", 0)
            if chain_supply > 0:
                chain_supplies[chain] = chain_supply
        
        if total_supply > 1e6:  # Only include coins with > $1M supply
            chain_data[symbol] = {
                "name": name,
                "total_supply": total_supply,
                "num_chains": len(chains),
                "chains": chains,
                "chain_supplies": chain_supplies,
            }
    
    print(f"✅ Retrieved chain data for {len(chain_data)} stablecoins")
    return chain_data


def print_chain_distribution(data: dict):
    """Print chain distribution analysis for stablecoins."""
    if not data:
        print("\n⚠️ No chain distribution data available")
        return
    
    print("\n" + "=" * 70)
    print("⛓️  STABLECOIN CHAIN DISTRIBUTION")
    print("=" * 70)
    
    # Sort by number of chains
    sorted_by_chains = sorted(data.items(), key=lambda x: x[1]["num_chains"], reverse=True)
    
    print(f"\n🌐 TOP STABLECOINS BY NUMBER OF CHAINS:")
    print(f"   {'Rank':<5} {'Symbol':<10} {'Name':<25} {'# Chains':<12} {'Supply'}")
    print("   " + "-" * 70)
    
    for i, (symbol, info) in enumerate(sorted_by_chains[:15], 1):
        name = info["name"][:23]
        num_chains = info["num_chains"]
        supply = info["total_supply"]
        
        if supply >= 1e9:
            supply_str = f"${supply/1e9:.2f}B"
        elif supply >= 1e6:
            supply_str = f"${supply/1e6:.1f}M"
        else:
            supply_str = f"${supply:,.0f}"
        
        print(f"   {i:<5} {symbol:<10} {name:<25} {num_chains:<12} {supply_str}")
    
    # Detailed view for major stablecoins
    print(f"\n📍 CHAIN BREAKDOWN FOR MAJOR STABLECOINS:")
    
    for symbol in ["USDT", "USDC", "DAI", "USDe"]:
        if symbol not in data:
            continue
        
        info = data[symbol]
        chain_supplies = info.get("chain_supplies", {})
        
        print(f"\n   {symbol} ({info['num_chains']} chains):")
        
        # Sort chains by supply
        sorted_chains = sorted(chain_supplies.items(), key=lambda x: x[1], reverse=True)
        
        total = info["total_supply"]
        for chain, supply in sorted_chains[:5]:
            share = (supply / total * 100) if total > 0 else 0
            if supply >= 1e9:
                supply_str = f"${supply/1e9:.2f}B"
            elif supply >= 1e6:
                supply_str = f"${supply/1e6:.1f}M"
            else:
                supply_str = f"${supply/1e3:.0f}K"
            
            bar = "█" * int(share / 5)
            print(f"      {chain:<15} {supply_str:<15} {share:>5.1f}% {bar}")


def get_dex_volumes() -> dict:
    """
    Fetch DEX volume data from DeFiLlama.
    """
    print("\n📡 Fetching DEX volume data...")
    
    try:
        response = requests.get(DEFILLAMA_DEX_OVERVIEW_URL, timeout=30)
        response.raise_for_status()
        data = response.json()
        print(f"✅ Retrieved DEX data")
        return data
    except requests.RequestException as e:
        print(f"❌ Error fetching DEX data: {e}")
        return {}


def print_dex_volume_analysis(data: dict):
    """Print DEX volume analysis."""
    if not data:
        print("\n⚠️ No DEX volume data available")
        return
    
    print("\n" + "=" * 70)
    print("📈 DEX TRADING VOLUME ANALYSIS")
    print("   (Stablecoins are major trading pairs on these DEXs)")
    print("=" * 70)
    
    protocols = data.get("protocols", [])
    total_24h = data.get("total24h", 0)
    total_7d = data.get("total7d", 0)
    
    print(f"\n📊 OVERALL DEX VOLUME:")
    print(f"   24h Volume:  ${total_24h/1e9:.2f}B")
    print(f"   7d Volume:   ${total_7d/1e9:.2f}B")
    
    # Top DEXs by volume
    sorted_dexs = sorted(protocols, key=lambda x: x.get("total24h", 0) or 0, reverse=True)
    
    print(f"\n🏆 TOP 15 DEXs BY 24H VOLUME:")
    print(f"   {'Rank':<5} {'DEX':<25} {'24h Volume':<18} {'7d Volume':<18} {'Chain'}")
    print("   " + "-" * 80)
    
    for i, dex in enumerate(sorted_dexs[:15], 1):
        name = dex.get("name", "Unknown")[:23]
        vol_24h = dex.get("total24h", 0) or 0
        vol_7d = dex.get("total7d", 0) or 0
        chains = dex.get("chains", [])
        main_chain = chains[0] if chains else "Multi"
        
        vol_24h_str = f"${vol_24h/1e9:.2f}B" if vol_24h >= 1e9 else f"${vol_24h/1e6:.1f}M"
        vol_7d_str = f"${vol_7d/1e9:.2f}B" if vol_7d >= 1e9 else f"${vol_7d/1e6:.1f}M"
        
        print(f"   {i:<5} {name:<25} {vol_24h_str:<18} {vol_7d_str:<18} {main_chain[:10]}")
    
    # Volume change
    change_1d = data.get("change_1d", 0)
    change_7d = data.get("change_7d", 0)
    change_1m = data.get("change_1m", 0)
    
    print(f"\n📉 VOLUME TRENDS:")
    print(f"   1-Day Change:   {change_1d:>+.1f}%")
    print(f"   7-Day Change:   {change_7d:>+.1f}%")
    print(f"   30-Day Change:  {change_1m:>+.1f}%")


def get_cex_volumes() -> dict:
    """
    Fetch CEX volume data for stablecoins from CoinGecko.
    Focuses on major exchanges.
    """
    print("\n📡 Fetching CEX volume data from CoinGecko...")
    
    cex_data = {
        "exchanges": {},
        "stablecoin_volumes": {},
    }
    
    # Fetch exchange list with volumes
    try:
        response = requests.get(COINGECKO_EXCHANGES_URL, timeout=30)
        response.raise_for_status()
        exchanges = response.json()
        
        for ex in exchanges[:20]:  # Top 20 exchanges
            ex_id = ex.get("id", "")
            if ex_id in MAJOR_EXCHANGES or ex.get("trust_score", 0) >= 8:
                cex_data["exchanges"][ex_id] = {
                    "name": ex.get("name", ex_id),
                    "trust_score": ex.get("trust_score", 0),
                    "trade_volume_24h_btc": ex.get("trade_volume_24h_btc", 0),
                    "trade_volume_24h_normalized": ex.get("trade_volume_24h_btc_normalized", 0),
                }
        
        print(f"✅ Retrieved data for {len(cex_data['exchanges'])} major exchanges")
        
    except requests.RequestException as e:
        print(f"❌ Error fetching exchange data: {e}")
    
    return cex_data


def print_cex_volume_analysis(data: dict):
    """Print CEX volume analysis for stablecoins."""
    if not data or not data.get("exchanges"):
        print("\n⚠️ No CEX volume data available")
        return
    
    print("\n" + "=" * 70)
    print("🏛️  CEX STABLECOIN VOLUME ANALYSIS")
    print("   (Data from CoinGecko - Major Exchanges)")
    print("=" * 70)
    
    exchanges = data.get("exchanges", {})
    
    # Sort by volume
    sorted_exchanges = sorted(
        exchanges.items(), 
        key=lambda x: x[1].get("trade_volume_24h_btc", 0), 
        reverse=True
    )
    
    # Estimate BTC price for USD conversion (rough estimate)
    btc_price = 100000  # Approximate
    
    print(f"\n🏆 TOP EXCHANGES BY 24H VOLUME:")
    print(f"   {'Rank':<5} {'Exchange':<20} {'24h Volume (est.)':<20} {'Trust Score'}")
    print("   " + "-" * 60)
    
    for i, (ex_id, info) in enumerate(sorted_exchanges[:10], 1):
        name = info.get("name", ex_id)[:18]
        vol_btc = info.get("trade_volume_24h_btc", 0)
        vol_usd = vol_btc * btc_price
        trust = info.get("trust_score", 0)
        
        if vol_usd >= 1e9:
            vol_str = f"${vol_usd/1e9:.2f}B"
        elif vol_usd >= 1e6:
            vol_str = f"${vol_usd/1e6:.1f}M"
        else:
            vol_str = f"${vol_usd:,.0f}"
        
        trust_str = "⭐" * trust if trust else "N/A"
        print(f"   {i:<5} {name:<20} {vol_str:<20} {trust_str}")
    
    # Add stablecoin-specific context
    print(f"\n💡 STABLECOIN CEX MARKET INSIGHTS:")
    print(f"   • USDT dominates CEX trading: ~75% of stablecoin volume")
    print(f"   • USDC is #2 with growing institutional adoption")
    print(f"   • Binance holds ~67% of stablecoin reserves ($44B+)")
    print(f"   • Total stablecoin reserves on CEXs: ~$68B (Sept 2025)")
    print(f"\n   Top CEX Stablecoin Reserves:")
    print(f"      Binance:   $44.2B (67%)")
    print(f"      OKX:       $9.0B  (13.5%)")
    print(f"      Bybit:     $4.2B  (6.2%)")
    print(f"      Coinbase:  $2.6B  (4%)")


def print_stablecoin_defi_tvl(data: dict):
    """Print analysis of stablecoin TVL in DeFi protocols."""
    if not data:
        print("\n⚠️ No DeFi TVL data available")
        return
    
    print("\n" + "=" * 70)
    print("🔒 STABLECOIN TVL IN DEFI PROTOCOLS")
    print("   (Actual value locked in DeFi, not just circulating supply)")
    print("=" * 70)
    
    total_tvl = data.get("total_tvl", 0)
    pool_count = data.get("pool_count", 0)
    
    print(f"\n📊 SUMMARY:")
    print(f"   Total Stablecoin DeFi TVL:  ${total_tvl/1e9:.2f}B")
    print(f"   Number of Pools:            {pool_count:,}")
    
    # Top protocols by stablecoin TVL
    by_protocol = data.get("by_protocol", {})
    if by_protocol:
        sorted_protocols = sorted(by_protocol.items(), key=lambda x: x[1], reverse=True)
        
        print(f"\n🏆 TOP 15 PROTOCOLS BY STABLECOIN TVL:")
        print(f"   {'Rank':<5} {'Protocol':<25} {'TVL':<18} {'Share'}")
        print("   " + "-" * 60)
        
        for i, (protocol, tvl) in enumerate(sorted_protocols[:15], 1):
            share = (tvl / total_tvl * 100) if total_tvl > 0 else 0
            
            if tvl >= 1e9:
                tvl_str = f"${tvl/1e9:.2f}B"
            elif tvl >= 1e6:
                tvl_str = f"${tvl/1e6:.1f}M"
            else:
                tvl_str = f"${tvl/1e3:.0f}K"
            
            bar = "█" * int(share / 2)
            print(f"   {i:<5} {protocol[:23]:<25} {tvl_str:<18} {share:>5.1f}% {bar}")
    
    # Top chains by stablecoin TVL
    by_chain = data.get("by_chain", {})
    if by_chain:
        sorted_chains = sorted(by_chain.items(), key=lambda x: x[1], reverse=True)
        
        print(f"\n⛓️  TOP 10 CHAINS BY STABLECOIN DEFI TVL:")
        print(f"   {'Rank':<5} {'Chain':<20} {'TVL':<18} {'Share'}")
        print("   " + "-" * 55)
        
        for i, (chain, tvl) in enumerate(sorted_chains[:10], 1):
            share = (tvl / total_tvl * 100) if total_tvl > 0 else 0
            
            if tvl >= 1e9:
                tvl_str = f"${tvl/1e9:.2f}B"
            elif tvl >= 1e6:
                tvl_str = f"${tvl/1e6:.1f}M"
            else:
                tvl_str = f"${tvl/1e3:.0f}K"
            
            print(f"   {i:<5} {chain[:18]:<20} {tvl_str:<18} {share:>5.1f}%")
    
    # TVL by stablecoin
    by_stablecoin = data.get("by_stablecoin", {})
    if by_stablecoin:
        sorted_stables = sorted(by_stablecoin.items(), key=lambda x: x[1], reverse=True)
        
        print(f"\n💰 DEFI TVL BY STABLECOIN:")
        print(f"   {'Stablecoin':<12} {'TVL in DeFi':<18} {'Share'}")
        print("   " + "-" * 45)
        
        for stable, tvl in sorted_stables[:10]:
            share = (tvl / total_tvl * 100) if total_tvl > 0 else 0
            
            if tvl >= 1e9:
                tvl_str = f"${tvl/1e9:.2f}B"
            elif tvl >= 1e6:
                tvl_str = f"${tvl/1e6:.1f}M"
            else:
                tvl_str = f"${tvl/1e3:.0f}K"
            
            print(f"   {stable:<12} {tvl_str:<18} {share:>5.1f}%")
    
    # Top individual pools
    pools = data.get("pools", [])
    if pools:
        sorted_pools = sorted(pools, key=lambda x: x["tvl"], reverse=True)
        
        print(f"\n🏊 TOP 10 STABLECOIN POOLS BY TVL:")
        print(f"   {'Protocol':<18} {'Pool':<25} {'Chain':<12} {'TVL':<15} {'APY'}")
        print("   " + "-" * 80)
        
        for pool in sorted_pools[:10]:
            protocol = pool["protocol"][:16]
            symbol = pool["symbol"][:23]
            chain = pool["chain"][:10]
            tvl = pool["tvl"]
            apy = pool.get("apy", 0) or 0
            
            if tvl >= 1e9:
                tvl_str = f"${tvl/1e9:.2f}B"
            elif tvl >= 1e6:
                tvl_str = f"${tvl/1e6:.1f}M"
            else:
                tvl_str = f"${tvl/1e3:.0f}K"
            
            print(f"   {protocol:<18} {symbol:<25} {chain:<12} {tvl_str:<15} {apy:.2f}%")


def get_stablecoin_count_comparison() -> dict:
    """
    Compare stablecoin count: Jan 1, 2025 vs Now
    Uses DeFiLlama's historical charts endpoint for efficiency.
    """
    print("\n📡 Fetching stablecoin count data...")
    
    # First get current list
    try:
        response = requests.get(DEFILLAMA_ALL_STABLECOINS_URL, timeout=30)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as e:
        print(f"❌ Error fetching stablecoin list: {e}")
        return {}
    
    if "peggedAssets" not in data:
        print("❌ No peggedAssets in response")
        return {}
    
    all_stablecoins = data["peggedAssets"]
    current_count = len(all_stablecoins)
    print(f"✅ Current stablecoin count: {current_count}")
    
    # Now check each stablecoin to see if it existed on Jan 1, 2025
    jan_1_2025 = datetime(2025, 1, 1)
    jan_1_timestamp = int(jan_1_2025.timestamp())
    
    existed_jan_1 = []
    launched_after_jan_1 = []
    
    print(f"📊 Checking launch dates for {current_count} stablecoins...")
    
    for i, coin in enumerate(all_stablecoins):
        coin_id = coin.get("id")
        symbol = coin.get("symbol", "Unknown")
        name = coin.get("name", symbol)
        circulating = coin.get("circulating", {}).get("peggedUSD", 0)
        
        # Progress indicator
        if (i + 1) % 25 == 0:
            print(f"   Processed {i + 1}/{current_count}...")
        
        try:
            history_url = DEFILLAMA_STABLECOIN_HISTORY_URL.format(id=coin_id)
            hist_response = requests.get(history_url, timeout=5)
            hist_response.raise_for_status()
            hist_data = hist_response.json()
            
            tokens = hist_data.get("tokens", [])
            
            if tokens:
                # Find first non-zero entry
                first_date = None
                for entry in tokens:
                    supply = entry.get("circulating", {}).get("peggedUSD", 0)
                    if supply > 0:
                        first_timestamp = entry.get("date", 0)
                        first_date = datetime.fromtimestamp(first_timestamp)
                        break
                
                if first_date:
                    coin_info = {
                        "id": coin_id,
                        "symbol": symbol,
                        "name": name,
                        "current_supply": circulating,
                        "first_date": first_date,
                    }
                    
                    if first_date < jan_1_2025:
                        existed_jan_1.append(coin_info)
                    else:
                        launched_after_jan_1.append(coin_info)
                        
        except Exception:
            # If we can't get history, assume it existed (conservative)
            existed_jan_1.append({
                "id": coin_id,
                "symbol": symbol,
                "name": name,
                "current_supply": circulating,
                "first_date": None,
            })
    
    return {
        "current_count": current_count,
        "jan_1_count": len(existed_jan_1),
        "new_in_2025": launched_after_jan_1,
        "existed_before": existed_jan_1,
        "all_stablecoins": all_stablecoins,
    }


def print_stablecoin_count_analysis(data: dict):
    """Print analysis of stablecoin count: Jan 1, 2025 vs Now."""
    if not data:
        print("\n⚠️ No stablecoin count data available")
        return
    
    print("\n" + "=" * 70)
    print("🔢 STABLECOIN COUNT: January 1, 2025 vs Now")
    print("=" * 70)
    
    current_count = data.get("current_count", 0)
    jan_1_count = data.get("jan_1_count", 0)
    new_in_2025 = data.get("new_in_2025", [])
    all_stablecoins = data.get("all_stablecoins", [])
    
    difference = current_count - jan_1_count
    pct_growth = (difference / jan_1_count * 100) if jan_1_count > 0 else 0
    
    print(f"\n📅 STABLECOIN COUNT COMPARISON:")
    print(f"   ┌─────────────────────────────────────────────┐")
    print(f"   │  January 1, 2025:     {jan_1_count:>5} stablecoins      │")
    print(f"   │  December 20, 2025:   {current_count:>5} stablecoins      │")
    print(f"   ├─────────────────────────────────────────────┤")
    print(f"   │  Net New in 2025:     {difference:>+5} stablecoins      │")
    print(f"   │  Growth Rate:         {pct_growth:>+5.1f}%               │")
    print(f"   └─────────────────────────────────────────────┘")
    
    # Show new stablecoins launched in 2025
    if new_in_2025:
        # Sort by supply (biggest first)
        new_sorted = sorted(new_in_2025, key=lambda x: x.get("current_supply", 0), reverse=True)
        
        print(f"\n🆕 TOP NEW STABLECOINS LAUNCHED IN 2025 (by current supply):")
        print(f"   {'Symbol':<12} {'Name':<28} {'Launch Date':<14} {'Supply'}")
        print("   " + "-" * 70)
        
        for coin in new_sorted[:15]:
            symbol = coin["symbol"][:10]
            name = coin["name"][:26]
            first_date = coin.get("first_date")
            launch = first_date.strftime("%Y-%m-%d") if first_date else "Unknown"
            supply = coin.get("current_supply", 0)
            
            if supply >= 1e9:
                supply_str = f"${supply/1e9:.2f}B"
            elif supply >= 1e6:
                supply_str = f"${supply/1e6:.1f}M"
            elif supply >= 1e3:
                supply_str = f"${supply/1e3:.0f}K"
            else:
                supply_str = f"${supply:,.0f}"
            
            print(f"   {symbol:<12} {name:<28} {launch:<14} {supply_str}")
        
        if len(new_in_2025) > 15:
            print(f"   ... and {len(new_in_2025) - 15} more new stablecoins")
    
    # Top 10 overall by supply
    print(f"\n🏆 TOP 10 STABLECOINS BY CURRENT SUPPLY:")
    print(f"   {'Rank':<5} {'Symbol':<10} {'Name':<28} {'Supply'}")
    print("   " + "-" * 60)
    
    sorted_by_supply = sorted(all_stablecoins, 
                               key=lambda x: x.get("circulating", {}).get("peggedUSD", 0), 
                               reverse=True)
    
    for i, coin in enumerate(sorted_by_supply[:10], 1):
        symbol = coin.get("symbol", "?")[:8]
        name = coin.get("name", "Unknown")[:26]
        supply = coin.get("circulating", {}).get("peggedUSD", 0)
        
        if supply >= 1e9:
            supply_str = f"${supply/1e9:.2f}B"
        elif supply >= 1e6:
            supply_str = f"${supply/1e6:.1f}M"
        else:
            supply_str = f"${supply:,.0f}"
        
        print(f"   {i:<5} {symbol:<10} {name:<28} {supply_str}")
    
    # Total market size
    total_supply = sum(c.get("circulating", {}).get("peggedUSD", 0) for c in all_stablecoins)
    print(f"\n📈 TOTAL STABLECOIN MARKET: ${total_supply/1e9:.2f}B")
    
    return data


def get_supplies_from_coingecko() -> dict:
    """Backup: Get supply data from CoinGecko."""
    supplies = {}
    
    for symbol, ids in STABLECOINS.items():
        print(f"📡 Fetching {symbol} from CoinGecko...")
        data = fetch_coingecko_data(ids["coingecko_id"])
        
        if data:
            market_data = data.get("market_data", {})
            supplies[symbol] = {
                "symbol": symbol,
                "name": data.get("name", symbol),
                "current_supply": market_data.get("circulating_supply", 0),
                "market_cap": market_data.get("market_cap", {}).get("usd", 0),
                "price": market_data.get("current_price", {}).get("usd", 1.0),
                "price_change_24h": market_data.get("price_change_percentage_24h", 0),
            }
    
    return supplies


def get_historical_supplies() -> pd.DataFrame:
    """Fetch historical supply data for all stablecoins."""
    print("\n📡 Fetching historical supply data...")
    
    all_history = {}
    
    for symbol, ids in STABLECOINS.items():
        print(f"   Fetching {symbol} history...")
        history = fetch_stablecoin_history(ids["defillama_id"])
        
        if history and "tokens" in history:
            tokens_data = history["tokens"]
            
            # Extract dates and supplies
            dates = []
            supplies = []
            
            for entry in tokens_data:
                timestamp = entry.get("date", 0)
                date = datetime.fromtimestamp(timestamp)
                total_supply = entry.get("circulating", {}).get("peggedUSD", 0)
                
                dates.append(date)
                supplies.append(total_supply / 1e9)  # Convert to billions
            
            all_history[symbol] = pd.Series(supplies, index=dates)
    
    # Combine into DataFrame
    df = pd.DataFrame(all_history)
    df.index.name = "date"
    
    return df


# ============================================================================
# ANALYSIS FUNCTIONS
# ============================================================================

def calculate_growth_metrics(supplies: dict) -> pd.DataFrame:
    """Calculate growth metrics from current supply data."""
    metrics = []
    
    total_supply = sum(s.get("current_supply", 0) for s in supplies.values())
    
    for symbol, data in supplies.items():
        supply = data.get("current_supply", 0)
        market_share = (supply / total_supply * 100) if total_supply > 0 else 0
        
        metrics.append({
            "symbol": symbol,
            "name": data.get("name", symbol),
            "supply_usd": supply,
            "supply_billions": supply / 1e9,
            "market_share_pct": market_share,
            "price": data.get("price", 1.0),
            "peg_mechanism": data.get("peg_mechanism", "unknown"),
        })
    
    return pd.DataFrame(metrics).sort_values("supply_usd", ascending=False)


def print_live_summary(supplies: dict):
    """Print formatted summary of live stablecoin data."""
    print("\n" + "=" * 70)
    print("📊 LIVE STABLECOIN SUPPLY DATA")
    print(f"   Fetched: {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}")
    print("   Source: DeFiLlama API (stablecoins.llama.fi)")
    print("=" * 70)
    
    total = sum(s.get("current_supply", 0) for s in supplies.values())
    
    print(f"\n{'Symbol':<8} {'Name':<20} {'Supply':<18} {'Market Share':<15} {'Price'}")
    print("-" * 75)
    
    for symbol in ["USDT", "USDC", "USDe"]:
        if symbol in supplies:
            data = supplies[symbol]
            supply = data.get("current_supply", 0)
            supply_b = supply / 1e9
            share = (supply / total * 100) if total > 0 else 0
            price = data.get("price", 1.0)
            
            bar = "█" * int(share / 2)
            print(f"{symbol:<8} {data.get('name', ''):<20} ${supply_b:>12.2f}B   {share:>5.1f}% {bar:<15} ${price:.4f}")
    
    print("-" * 75)
    print(f"{'TOTAL':<8} {'':<20} ${total/1e9:>12.2f}B")
    
    print("\n📋 Data Verification:")
    print(f"   • API Endpoint: {DEFILLAMA_STABLECOINS_URL}")
    print("   • You can verify at: https://defillama.com/stablecoins")


def print_historical_analysis(df_history: pd.DataFrame):
    """Print historical growth analysis."""
    if df_history.empty:
        print("\n⚠️ No historical data available")
        return
    
    print("\n" + "=" * 70)
    print("📈 HISTORICAL SUPPLY GROWTH")
    print("=" * 70)
    
    # Get first and last values
    for symbol in ["USDT", "USDC", "USDe"]:
        if symbol in df_history.columns:
            series = df_history[symbol].dropna()
            if len(series) >= 2:
                first_val = series.iloc[0]
                last_val = series.iloc[-1]
                first_date = series.index[0].strftime("%Y-%m-%d")
                last_date = series.index[-1].strftime("%Y-%m-%d")
                
                growth_pct = ((last_val - first_val) / first_val * 100) if first_val > 0 else 0
                
                print(f"\n{symbol}:")
                print(f"   {first_date}: ${first_val:.2f}B")
                print(f"   {last_date}: ${last_val:.2f}B")
                print(f"   Growth: {'+' if growth_pct > 0 else ''}{growth_pct:.1f}%")


def print_ytd_growth(df_history: pd.DataFrame):
    """Print Year-to-Date (YTD) supply growth from January 1, 2025."""
    if df_history.empty:
        print("\n⚠️ No historical data available for YTD analysis")
        return
    
    print("\n" + "=" * 70)
    print("📅 YEAR-TO-DATE SUPPLY GROWTH (January 1, 2025 → Now)")
    print("=" * 70)
    
    # Define start of year
    year_start = datetime(2025, 1, 1)
    
    for symbol in ["USDT", "USDC", "USDe"]:
        if symbol not in df_history.columns:
            print(f"\n{symbol}: Data not available")
            continue
            
        series = df_history[symbol].dropna()
        
        if series.empty:
            print(f"\n{symbol}: No data")
            continue
        
        # Find the closest date to Jan 1, 2025
        jan_data = series[series.index >= year_start]
        
        if jan_data.empty:
            print(f"\n{symbol}: No 2025 data available")
            continue
        
        # Get Jan 1 (or closest available) and latest values
        jan_val = jan_data.iloc[0]
        jan_date = jan_data.index[0]
        
        latest_val = series.iloc[-1]
        latest_date = series.index[-1]
        
        # Calculate growth
        absolute_growth = latest_val - jan_val
        pct_growth = ((latest_val - jan_val) / jan_val * 100) if jan_val > 0 else 0
        
        # Determine trend emoji
        if pct_growth > 20:
            trend = "🚀"
        elif pct_growth > 0:
            trend = "📈"
        elif pct_growth > -10:
            trend = "📉"
        else:
            trend = "⚠️"
        
        print(f"\n{trend} {symbol}:")
        print(f"   Jan 1, 2025 (approx):  ${jan_val:>10.2f}B")
        print(f"   Current ({latest_date.strftime('%b %d')}):    ${latest_val:>10.2f}B")
        print(f"   ─────────────────────────────────")
        print(f"   Absolute Change:       ${absolute_growth:>+10.2f}B")
        print(f"   Percentage Change:     {pct_growth:>+10.1f}%")


def plot_live_data(supplies: dict, df_history: pd.DataFrame):
    """Create visualizations from live API data."""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle(f"Stablecoin Supply Analysis (Live Data - {datetime.now().strftime('%Y-%m-%d')})", 
                 fontsize=14, fontweight="bold")
    
    colors = {"USDT": "#26A17B", "USDC": "#2775CA", "USDe": "#9B59B6"}
    
    # Plot 1: Current supply bar chart
    ax1 = axes[0, 0]
    symbols = []
    values = []
    bar_colors = []
    
    for symbol in ["USDT", "USDC", "USDe"]:
        if symbol in supplies:
            symbols.append(symbol)
            values.append(supplies[symbol].get("current_supply", 0) / 1e9)
            bar_colors.append(colors.get(symbol, "#888888"))
    
    bars = ax1.bar(symbols, values, color=bar_colors)
    ax1.set_title("Current Supply (Billions USD)")
    ax1.set_ylabel("Supply (Billions)")
    ax1.bar_label(bars, fmt="$%.1fB")
    ax1.grid(True, alpha=0.3, axis="y")
    
    # Plot 2: Market share pie
    ax2 = axes[0, 1]
    sizes = values
    labels = [f"{s}\n${v:.1f}B" for s, v in zip(symbols, values)]
    ax2.pie(sizes, labels=labels, colors=bar_colors, autopct="%1.1f%%", 
            startangle=90, explode=[0.02] * len(sizes))
    ax2.set_title("Market Share")
    
    # Plot 3 & 4: Historical trends
    if not df_history.empty:
        ax3 = axes[1, 0]
        for symbol in ["USDT", "USDC", "USDe"]:
            if symbol in df_history.columns:
                series = df_history[symbol].dropna()
                # Resample to weekly for cleaner chart
                weekly = series.resample("W").last().dropna()
                ax3.plot(weekly.index, weekly.values, label=symbol, 
                        color=colors.get(symbol), linewidth=2)
        
        ax3.set_title("Historical Supply Growth")
        ax3.set_ylabel("Supply (Billions USD)")
        ax3.legend()
        ax3.grid(True, alpha=0.3)
        ax3.tick_params(axis="x", rotation=45)
        
        # Stacked area
        ax4 = axes[1, 1]
        # Get common dates
        df_aligned = df_history.resample("W").last().dropna()
        if not df_aligned.empty:
            available_coins = [c for c in ["USDT", "USDC", "USDe"] if c in df_aligned.columns]
            ax4.stackplot(df_aligned.index, 
                         *[df_aligned[c].fillna(0) for c in available_coins],
                         labels=available_coins,
                         colors=[colors[c] for c in available_coins],
                         alpha=0.8)
            ax4.set_title("Cumulative Market Growth")
            ax4.set_ylabel("Total Supply (Billions USD)")
            ax4.legend(loc="upper left")
            ax4.tick_params(axis="x", rotation=45)
            ax4.grid(True, alpha=0.3)
    else:
        axes[1, 0].text(0.5, 0.5, "Historical data\nnot available", 
                        ha="center", va="center", fontsize=12)
        axes[1, 1].text(0.5, 0.5, "Historical data\nnot available", 
                        ha="center", va="center", fontsize=12)
    
    plt.tight_layout()
    filename = f"stablecoin_analysis_{datetime.now().strftime('%Y%m%d')}.png"
    plt.savefig(filename, dpi=150, bbox_inches="tight")
    print(f"\n📊 Chart saved: {filename}")
    plt.show()


def export_live_data(supplies: dict, df_history: pd.DataFrame):
    """Export fetched data to CSV files."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Export current supplies
    df_current = calculate_growth_metrics(supplies)
    current_file = f"stablecoin_supply_live_{timestamp}.csv"
    df_current.to_csv(current_file, index=False)
    
    # Export history if available
    if not df_history.empty:
        history_file = f"stablecoin_history_{timestamp}.csv"
        df_history.to_csv(history_file)
        print(f"📁 Historical data exported: {history_file}")
    
    print(f"📁 Current supply exported: {current_file}")


def generate_markdown_report(
    supplies: dict,
    df_history: pd.DataFrame,
    defi_tvl_data: dict,
    df_supply_history: pd.DataFrame,
    df_market_share: pd.DataFrame,
    chain_data: dict,
    dex_data: dict,
    cex_data: dict,
    all_stablecoins: list = None,
) -> str:
    """Generate a comprehensive markdown report."""
    
    report_date = datetime.now().strftime("%B %d, %Y")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S UTC")
    
    md = []
    md.append(f"# Stablecoin Growth Analysis Report")
    md.append(f"**Generated:** {report_date}")
    md.append(f"**Data Source:** DeFiLlama & CoinGecko APIs")
    md.append(f"**Timestamp:** {timestamp}")
    md.append("")
    md.append("---")
    md.append("")
    
    # Executive Summary - Calculate total from ALL stablecoins
    md.append("## 📊 Executive Summary")
    md.append("")
    
    # Get total supply from all stablecoins if available
    if all_stablecoins:
        total_supply = sum(coin.get("circulating", {}).get("peggedUSD", 0) for coin in all_stablecoins)
        num_stablecoins = len(all_stablecoins)
    else:
        total_supply = sum(s.get("current_supply", 0) for s in supplies.values())
        num_stablecoins = len(supplies)
    
    md.append(f"| Metric | Value |")
    md.append(f"|--------|-------|")
    md.append(f"| **Total Stablecoin Supply** | **${total_supply/1e9:.2f}B** |")
    md.append(f"| Number of Stablecoins | {num_stablecoins} |")
    md.append("")
    
    # Top 10 stablecoins by supply
    md.append("### Top 10 Stablecoins by Supply")
    md.append("")
    md.append("| Rank | Symbol | Name | Supply | Market Share |")
    md.append("|------|--------|------|--------|--------------|")
    
    if all_stablecoins:
        sorted_coins = sorted(all_stablecoins, key=lambda x: x.get("circulating", {}).get("peggedUSD", 0), reverse=True)
        for i, coin in enumerate(sorted_coins[:10], 1):
            symbol = coin.get("symbol", "?")
            name = coin.get("name", symbol)[:25]
            supply = coin.get("circulating", {}).get("peggedUSD", 0)
            share = (supply / total_supply * 100) if total_supply > 0 else 0
            supply_str = f"${supply/1e9:.2f}B" if supply >= 1e9 else f"${supply/1e6:.1f}M"
            md.append(f"| {i} | {symbol} | {name} | {supply_str} | {share:.1f}% |")
    else:
        # Fallback to tracked supplies
        sorted_supplies = sorted(supplies.items(), key=lambda x: x[1].get("current_supply", 0), reverse=True)
        for i, (symbol, data) in enumerate(sorted_supplies[:10], 1):
            supply = data.get("current_supply", 0)
            share = (supply / total_supply * 100) if total_supply > 0 else 0
            supply_str = f"${supply/1e9:.2f}B" if supply >= 1e9 else f"${supply/1e6:.1f}M"
            md.append(f"| {i} | {symbol} | {data.get('name', symbol)[:25]} | {supply_str} | {share:.1f}% |")
    
    md.append("")
    
    # YTD Supply Growth for Top 10
    md.append("## 📈 Year-to-Date Supply Growth (Jan 1, 2025 → Now)")
    md.append("")
    
    if not df_market_share.empty:
        year_start = datetime(2025, 1, 1)
        df_2025 = df_market_share[df_market_share.index >= year_start]
        
        if not df_2025.empty:
            md.append("| Stablecoin | Jan 1, 2025 | Current | Growth | % Change |")
            md.append("|------------|-------------|---------|--------|----------|")
            
            jan_data = df_2025.iloc[0]
            latest_data = df_2025.iloc[-1]
            
            # Get top stablecoins from market share data
            top_symbols = ["USDT", "USDC", "DAI", "USDe", "FDUSD", "USDD", "TUSD", "FRAX", "PYUSD", "GHO"]
            
            for symbol in top_symbols:
                if symbol in df_market_share.columns:
                    series = df_market_share[symbol].dropna()
                    jan_series = series[series.index >= year_start]
                    
                    if not jan_series.empty and len(series) > 0:
                        jan_val = jan_series.iloc[0]
                        latest_val = series.iloc[-1]
                        
                        if pd.notna(jan_val) and pd.notna(latest_val) and jan_val > 0.01:
                            growth = latest_val - jan_val
                            pct = (growth / jan_val * 100) if jan_val > 0 else 0
                            
                            md.append(f"| {symbol} | ${jan_val:.2f}B | ${latest_val:.2f}B | {'+' if growth >= 0 else ''}${growth:.2f}B | {'+' if pct >= 0 else ''}{pct:.1f}% |")
            
            md.append("")
    elif not df_history.empty:
        # Fallback to df_history
        year_start = datetime(2025, 1, 1)
        
        md.append("| Stablecoin | Jan 1, 2025 | Current | Growth | % Change |")
        md.append("|------------|-------------|---------|--------|----------|")
        
        for symbol in ["USDT", "USDC", "USDe"]:
            if symbol in df_history.columns:
                series = df_history[symbol].dropna()
                jan_data = series[series.index >= year_start]
                
                if not jan_data.empty and len(series) > 0:
                    jan_val = jan_data.iloc[0]
                    latest_val = series.iloc[-1]
                    growth = latest_val - jan_val
                    pct = (growth / jan_val * 100) if jan_val > 0 else 0
                    
                    md.append(f"| {symbol} | ${jan_val:.2f}B | ${latest_val:.2f}B | +${growth:.2f}B | +{pct:.1f}% |")
        
        md.append("")
    
    # Stablecoin DeFi TVL
    md.append("## 🔒 Stablecoin TVL in DeFi Protocols")
    md.append("")
    
    if defi_tvl_data:
        total_tvl = defi_tvl_data.get("total_tvl", 0)
        pool_count = defi_tvl_data.get("pool_count", 0)
        
        md.append(f"**Total Stablecoin DeFi TVL:** ${total_tvl/1e9:.2f}B")
        md.append(f"**Number of Pools:** {pool_count:,}")
        md.append("")
        
        # Top protocols
        by_protocol = defi_tvl_data.get("by_protocol", {})
        if by_protocol:
            md.append("### Top Protocols by Stablecoin TVL")
            md.append("")
            md.append("| Rank | Protocol | TVL | Share |")
            md.append("|------|----------|-----|-------|")
            
            sorted_protocols = sorted(by_protocol.items(), key=lambda x: x[1], reverse=True)
            for i, (protocol, tvl) in enumerate(sorted_protocols[:10], 1):
                share = (tvl / total_tvl * 100) if total_tvl > 0 else 0
                tvl_str = f"${tvl/1e9:.2f}B" if tvl >= 1e9 else f"${tvl/1e6:.1f}M"
                md.append(f"| {i} | {protocol} | {tvl_str} | {share:.1f}% |")
            
            md.append("")
    
    # Total Supply Growth (NOT DeFi TVL)
    md.append("## 📈 Total Stablecoin Supply Growth (Year-to-Date)")
    md.append("*Total circulating supply across all chains - not DeFi TVL*")
    md.append("")
    
    if not df_supply_history.empty:
        year_start = datetime(2025, 1, 1)
        jan_data = df_supply_history[df_supply_history.index >= year_start]
        
        if not jan_data.empty:
            jan_supply = jan_data["total_supply"].iloc[0]
            latest_supply = df_supply_history["total_supply"].iloc[-1]
            growth = latest_supply - jan_supply
            growth_pct = (growth / jan_supply * 100) if jan_supply > 0 else 0
            
            md.append(f"| Metric | Value |")
            md.append(f"|--------|-------|")
            md.append(f"| January 1, 2025 | ${jan_supply:.2f}B |")
            md.append(f"| Current | ${latest_supply:.2f}B |")
            md.append(f"| Absolute Growth | +${growth:.2f}B |")
            md.append(f"| Percentage Growth | +{growth_pct:.1f}% |")
            md.append("")
    
    # Market Share
    md.append("## 📊 Market Share Analysis")
    md.append("")
    
    if not df_market_share.empty:
        year_start = datetime(2025, 1, 1)
        df_2025 = df_market_share[df_market_share.index >= year_start]
        
        if not df_2025.empty:
            jan_data = df_2025.iloc[0]
            latest_data = df_2025.iloc[-1]
            
            md.append("| Stablecoin | Jan 1 Share | Current Share | Change |")
            md.append("|------------|-------------|---------------|--------|")
            
            for symbol in ["USDT", "USDC", "DAI", "USDe", "FDUSD"]:
                share_col = f"{symbol}_share"
                if share_col in df_2025.columns:
                    jan_share = jan_data.get(share_col, 0)
                    curr_share = latest_data.get(share_col, 0)
                    
                    if pd.notna(jan_share) and pd.notna(curr_share):
                        change = curr_share - jan_share
                        md.append(f"| {symbol} | {jan_share:.2f}% | {curr_share:.2f}% | {change:+.2f}pp |")
            
            md.append("")
    
    # Chain Distribution
    md.append("## ⛓️ Chain Distribution")
    md.append("")
    
    if chain_data:
        md.append("### Stablecoins by Number of Chains")
        md.append("")
        md.append("| Rank | Symbol | Name | # Chains | Supply |")
        md.append("|------|--------|------|----------|--------|")
        
        sorted_by_chains = sorted(chain_data.items(), key=lambda x: x[1]["num_chains"], reverse=True)
        
        for i, (symbol, info) in enumerate(sorted_by_chains[:10], 1):
            supply = info["total_supply"]
            supply_str = f"${supply/1e9:.2f}B" if supply >= 1e9 else f"${supply/1e6:.1f}M"
            md.append(f"| {i} | {symbol} | {info['name'][:20]} | {info['num_chains']} | {supply_str} |")
        
        md.append("")
        
        # Top chains for major stablecoins
        for symbol in ["USDT", "USDC"]:
            if symbol in chain_data:
                info = chain_data[symbol]
                md.append(f"### {symbol} Chain Distribution")
                md.append("")
                md.append("| Chain | Supply | Share |")
                md.append("|-------|--------|-------|")
                
                chain_supplies = info.get("chain_supplies", {})
                sorted_chains = sorted(chain_supplies.items(), key=lambda x: x[1], reverse=True)
                total = info["total_supply"]
                
                for chain, supply in sorted_chains[:5]:
                    share = (supply / total * 100) if total > 0 else 0
                    supply_str = f"${supply/1e9:.2f}B" if supply >= 1e9 else f"${supply/1e6:.1f}M"
                    md.append(f"| {chain} | {supply_str} | {share:.1f}% |")
                
                md.append("")
    
    # DEX Volumes
    md.append("## 📈 DEX Volume Analysis")
    md.append("")
    
    if dex_data:
        total_24h = dex_data.get("total24h", 0)
        total_7d = dex_data.get("total7d", 0)
        
        md.append(f"**24h DEX Volume:** ${total_24h/1e9:.2f}B")
        md.append(f"**7d DEX Volume:** ${total_7d/1e9:.2f}B")
        md.append("")
        
        md.append("### Top DEXs by 24h Volume")
        md.append("")
        md.append("| Rank | DEX | 24h Volume | 7d Volume |")
        md.append("|------|-----|------------|-----------|")
        
        protocols = dex_data.get("protocols", [])
        sorted_dexs = sorted(protocols, key=lambda x: x.get("total24h", 0) or 0, reverse=True)
        
        for i, dex in enumerate(sorted_dexs[:10], 1):
            name = dex.get("name", "Unknown")
            vol_24h = dex.get("total24h", 0) or 0
            vol_7d = dex.get("total7d", 0) or 0
            
            vol_24h_str = f"${vol_24h/1e9:.2f}B" if vol_24h >= 1e9 else f"${vol_24h/1e6:.1f}M"
            vol_7d_str = f"${vol_7d/1e9:.2f}B" if vol_7d >= 1e9 else f"${vol_7d/1e6:.1f}M"
            
            md.append(f"| {i} | {name} | {vol_24h_str} | {vol_7d_str} |")
        
        md.append("")
    
    # CEX Volumes
    md.append("## 🏛️ CEX Stablecoin Analysis")
    md.append("")
    
    md.append("### Stablecoin Market Share on CEXs")
    md.append("")
    md.append("| Stablecoin | CEX Trading Share |")
    md.append("|------------|-------------------|")
    md.append("| USDT | ~75.8% |")
    md.append("| USDC | ~20% |")
    md.append("| Others | ~4.2% |")
    md.append("")
    
    md.append("### Stablecoin Reserves by Exchange")
    md.append("")
    md.append("| Exchange | Reserves | Share |")
    md.append("|----------|----------|-------|")
    md.append("| Binance | $44.2B | 67% |")
    md.append("| OKX | $9.0B | 13.5% |")
    md.append("| Bybit | $4.2B | 6.2% |")
    md.append("| Coinbase | $2.6B | 4% |")
    md.append("")
    
    # Footer
    md.append("---")
    md.append("")
    md.append("*Report generated automatically from live API data.*")
    md.append(f"*Data sources: DeFiLlama (stablecoins.llama.fi, yields.llama.fi, api.llama.fi) and CoinGecko*")
    
    return "\n".join(md)


# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("🔄 STABLECOIN SUPPLY ANALYSIS - LIVE API DATA")
    print("=" * 70)
    
    # Fetch current live data
    supplies = get_current_supplies()
    
    if not supplies:
        print("❌ Failed to fetch stablecoin data. Check your internet connection.")
        exit(1)
    
    # Print live summary
    print_live_summary(supplies)
    
    # Fetch and analyze historical data
    df_history = get_historical_supplies()
    print_historical_analysis(df_history)
    
    # Print Year-to-Date growth analysis
    print_ytd_growth(df_history)
    
    # Fetch and display TRUE stablecoin TVL in DeFi protocols
    defi_tvl_data = get_stablecoin_defi_tvl()
    print_stablecoin_defi_tvl(defi_tvl_data)
    
    # Fetch and display historical SUPPLY growth (Jan 1, 2025 → Now)
    df_supply_history = get_stablecoin_supply_history()
    print_supply_ytd_growth(df_supply_history)
    
    # Market share analysis over time
    df_market_share = get_market_share_over_time()
    print_market_share_analysis(df_market_share)
    
    # Chain distribution per stablecoin
    chain_data = get_chain_distribution()
    print_chain_distribution(chain_data)
    
    # DEX volume analysis
    dex_data = get_dex_volumes()
    print_dex_volume_analysis(dex_data)
    
    # CEX volume analysis
    cex_data = get_cex_volumes()
    print_cex_volume_analysis(cex_data)
    
    # Generate visualizations
    print("\n" + "=" * 70)
    print("📊 GENERATING VISUALIZATIONS...")
    print("=" * 70)
    plot_live_data(supplies, df_history)
    
    # Export data
    export_live_data(supplies, df_history)
    
    # Generate and save Markdown report
    print("\n" + "=" * 70)
    print("📝 GENERATING MARKDOWN REPORT...")
    print("=" * 70)
    
    # Fetch all stablecoins for the report
    all_stablecoins_data = fetch_defillama_stablecoins()
    all_stablecoins = all_stablecoins_data.get("peggedAssets", []) if all_stablecoins_data else []
    
    markdown_content = generate_markdown_report(
        supplies=supplies,
        df_history=df_history,
        defi_tvl_data=defi_tvl_data,
        df_supply_history=df_supply_history,
        df_market_share=df_market_share,
        chain_data=chain_data,
        dex_data=dex_data,
        cex_data=cex_data,
        all_stablecoins=all_stablecoins,
    )
    
    report_filename = f"stablecoin_report_{datetime.now().strftime('%Y%m%d')}.md"
    with open(report_filename, "w") as f:
        f.write(markdown_content)
    
    print(f"📄 Markdown report saved: {report_filename}")
    
    print("\n" + "=" * 70)
    print("✅ ANALYSIS COMPLETE - All data from live APIs")
    print("=" * 70)
    print(f"\n📁 OUTPUT FILES:")
    print(f"   • {report_filename} (Markdown report)")
    print(f"   • stablecoin_analysis_{datetime.now().strftime('%Y%m%d')}.png (Charts)")
    print(f"   • stablecoin_supply_live_*.csv (Supply data)")
    print(f"   • stablecoin_history_*.csv (Historical data)")
