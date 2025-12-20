"""
Quick Stablecoin Count Comparison: Jan 1, 2025 vs Now
Fetches data from DeFiLlama API
"""

import requests
from datetime import datetime

DEFILLAMA_URL = "https://stablecoins.llama.fi/stablecoins?includePrices=true"
DEFILLAMA_HISTORY_URL = "https://stablecoins.llama.fi/stablecoin/{id}"

def main():
    print("\n" + "=" * 60)
    print("🔢 STABLECOIN COUNT: Jan 1, 2025 vs Now")
    print("=" * 60)
    
    # Fetch current stablecoin list
    print("\n📡 Fetching stablecoin data from DeFiLlama...")
    response = requests.get(DEFILLAMA_URL, timeout=30)
    data = response.json()
    
    all_coins = data["peggedAssets"]
    current_count = len(all_coins)
    print(f"✅ Found {current_count} stablecoins total")
    
    # Check each stablecoin's launch date
    jan_1_2025 = datetime(2025, 1, 1)
    
    existed_jan_1 = 0
    new_in_2025 = []
    
    print(f"\n📊 Checking launch dates...")
    
    for i, coin in enumerate(all_coins):
        coin_id = coin.get("id")
        symbol = coin.get("symbol", "?")
        name = coin.get("name", symbol)
        supply = coin.get("circulating", {}).get("peggedUSD", 0)
        
        if (i + 1) % 50 == 0:
            print(f"   Progress: {i + 1}/{current_count}")
        
        try:
            hist_url = DEFILLAMA_HISTORY_URL.format(id=coin_id)
            hist_resp = requests.get(hist_url, timeout=5)
            tokens = hist_resp.json().get("tokens", [])
            
            # Find first date with supply > 0
            first_date = None
            for entry in tokens:
                if entry.get("circulating", {}).get("peggedUSD", 0) > 0:
                    first_date = datetime.fromtimestamp(entry.get("date", 0))
                    break
            
            if first_date and first_date < jan_1_2025:
                existed_jan_1 += 1
            elif first_date:
                new_in_2025.append({
                    "symbol": symbol,
                    "name": name,
                    "supply": supply,
                    "launch": first_date
                })
            else:
                existed_jan_1 += 1  # Conservative: assume existed
                
        except Exception:
            existed_jan_1 += 1  # Conservative: assume existed
    
    # Results
    new_count = len(new_in_2025)
    
    print("\n" + "=" * 60)
    print("📅 RESULTS")
    print("=" * 60)
    print(f"""
   ┌─────────────────────────────────────────────┐
   │  Stablecoins on Jan 1, 2025:   {existed_jan_1:>4}         │
   │  Stablecoins now (Dec 2025):   {current_count:>4}         │
   ├─────────────────────────────────────────────┤
   │  NEW STABLECOINS IN 2025:      {new_count:>+4}         │
   │  Growth:                       {(new_count/existed_jan_1*100) if existed_jan_1 else 0:>+.1f}%        │
   └─────────────────────────────────────────────┘
""")
    
    if new_in_2025:
        # Sort by supply
        new_sorted = sorted(new_in_2025, key=lambda x: x["supply"], reverse=True)
        
        print("🆕 TOP NEW STABLECOINS LAUNCHED IN 2025:")
        print(f"   {'Symbol':<10} {'Name':<30} {'Launch':<12} {'Supply'}")
        print("   " + "-" * 65)
        
        for coin in new_sorted[:10]:
            sym = coin["symbol"][:8]
            nm = coin["name"][:28]
            dt = coin["launch"].strftime("%Y-%m-%d")
            sup = coin["supply"]
            
            if sup >= 1e9:
                sup_str = f"${sup/1e9:.2f}B"
            elif sup >= 1e6:
                sup_str = f"${sup/1e6:.1f}M"
            else:
                sup_str = f"${sup/1e3:.0f}K"
            
            print(f"   {sym:<10} {nm:<30} {dt:<12} {sup_str}")
    
    print("\n✅ Done!")

if __name__ == "__main__":
    main()

