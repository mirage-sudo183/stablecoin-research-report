# Stablecoin Research Report

A comprehensive analysis of the 2025 stablecoin market with live data from DeFiLlama and CoinGecko APIs.

## 📊 Overview

This project provides:
- **Python Analysis**: Fetches and analyzes stablecoin supply, growth, DeFi TVL, chain distribution, and exchange volumes
- **Mobile-First Frontend**: A "Spotify Wrapped"-style visualization of the year in stablecoins

## 🚀 Quick Start

### Python Analysis

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run analysis
python stablecoin_analysis.py
```

This generates:
- `stablecoin_report_YYYYMMDD.md` - Full markdown report
- `stablecoin_history_*.csv` - Historical data
- `stablecoin_supply_live_*.csv` - Live supply snapshot

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) to view the mobile-first stablecoin wrapped experience.

## 📱 Mobile-First Frontend

The frontend is designed **mobile-first** for iPhone/Android users:

- **Primary target**: 390×844 viewport (iPhone 14/15)
- **Stories experience**: Scroll-snap slides like Instagram Stories
- **Touch-optimized**: 44px+ tap targets, no hover-only UI
- **Safe area support**: Handles notches and home indicators

### Testing

1. Chrome DevTools → Toggle Device Toolbar → iPhone 14 Pro
2. Verify scroll-snap behavior and content fit
3. Test on actual iOS Safari for safe areas

See [frontend/README.md](frontend/README.md) for detailed documentation.

## 📈 Key Metrics (Dec 2025)

| Metric | Value |
|--------|-------|
| Total Stablecoin Supply | $308.3B |
| YTD Growth | +$103.1B (+50.1%) |
| Number of Stablecoins | 317 |
| DeFi TVL | $18.6B |

### Market Leaders

| Rank | Stablecoin | Supply | Share |
|------|------------|--------|-------|
| 1 | USDT | $186.3B | 60.4% |
| 2 | USDC | $77.1B | 25.0% |
| 3 | USDS | $6.8B | 2.2% |

## 🗂 Project Structure

```
├── stablecoin_analysis.py   # Main Python analysis script
├── requirements.txt         # Python dependencies
├── stablecoin_report_*.md   # Generated reports
├── frontend/                # Next.js mobile-first app
│   ├── src/
│   │   ├── app/            # Next.js pages
│   │   ├── components/     # React components
│   │   └── data/           # Stablecoin data
│   └── README.md           # Frontend docs
└── README.md               # This file
```

## 📝 Data Sources

- [DeFiLlama Stablecoins API](https://stablecoins.llama.fi)
- [DeFiLlama Yields API](https://yields.llama.fi)
- [CoinGecko API](https://www.coingecko.com/en/api)

## License

MIT
