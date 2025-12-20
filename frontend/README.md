# Stablecoin Wrapped 2025 - Frontend

A mobile-first, "Spotify Wrapped"-style visualization of 2025 stablecoin market data.

## 🎯 Design Philosophy

**Mobile-First, Always.** Every design decision prioritizes iPhone/Android users:

- Primary target: **390×844 viewport** (iPhone 14/15 class)
- Touch-first interactions with 44px+ tap targets
- Scroll-snap "stories" experience on mobile
- Safe area support for notches and home indicators

## 🚀 Quick Start

```bash
cd frontend
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) in your browser.

## 📱 Mobile-First Features

### Stories-Style Navigation
- **Scroll snap** (y mandatory) on mobile for Instagram Stories feel
- **Story dots** indicator at top (mobile only)
- **Vertical rail** navigation (desktop only)
- Optional tap-to-advance (disabled by default)

### Safe Areas
CSS variables handle notch/home indicator spacing:
```css
--safe-area-inset-top
--safe-area-inset-bottom
```

### Touch Optimization
- All interactive elements ≥ 44px
- `.tap-feedback` class for micro-interactions
- No hover-only UI states

### Performance
- Simple CSS animations (no heavy filters)
- Scroll-snap with `-webkit-overflow-scrolling: touch`
- Content fits within 100dvh on each slide

## 📐 Testing

### Recommended Testing Steps

1. **Chrome DevTools Device Emulation**
   - Open DevTools → Toggle Device Toolbar
   - Select "iPhone 14 Pro" (390×844)
   - Test scroll-snap behavior
   - Verify no content overflow

2. **iOS Safari Check**
   - Safe areas render correctly
   - Share sheet works via Web Share API
   - Scroll snap feels smooth

3. **Android Chrome**
   - Test on Pixel 7 (412×915) emulation
   - Verify nav bar spacing

### Dev Utility
A `ViewportHint` component shows current dimensions in development:
```
390×844 (xs)
```

## 🏗 Project Structure

```
src/
├── app/
│   ├── page.tsx         # Main scroll container + navigation logic
│   ├── layout.tsx       # Viewport meta, safe areas
│   └── globals.css      # Mobile utilities, snap styles
├── components/
│   ├── MobileStoryDots.tsx   # Top story indicator (mobile)
│   ├── ShareButton.tsx       # Floating share (mobile)
│   ├── SlideShell.tsx        # Safe-area-aware slide wrapper
│   ├── SwipeCue.tsx          # "Swipe up" animation
│   ├── ViewportHint.tsx      # Dev viewport display
│   └── slides/
│       ├── OpeningSlide.tsx
│       ├── BigNumbersSlide.tsx
│       ├── LeadersSlide.tsx
│       ├── GrowthSlide.tsx
│       ├── MacroGrowthSlide.tsx
│       ├── DeFiUsageSlide.tsx
│       ├── ChainReachSlide.tsx
│       ├── TradingVelocitySlide.tsx
│       ├── CEXRealityCheckSlide.tsx
│       └── ClosingSlide.tsx
└── data/
    └── stablecoinData.ts    # All metrics
```

## 🎨 Design System

### Typography (Mobile)
- Headings: `clamp(1.5rem, 6vw, 2.5rem)`
- Big numbers: `clamp(2rem, 8vw, 3.5rem)`
- Body: 14-16px, max ~28 characters per line

### Spacing
- Slide padding: `px-5` (20px sides)
- Card padding: `p-5` (20px all)
- Gap between cards: `gap-3` (12px)

### Colors
```css
--color-usdt: #26A17B
--color-usdc: #2775CA
--color-usde: #9B59B6
--color-positive: #10B981
--color-negative: #EF4444
```

## ⚙️ Configuration

### Enable Tap Navigation
In `page.tsx`, toggle:
```typescript
const ENABLE_TAP_NAVIGATION = true; // Default: false
```
When enabled:
- Tap bottom 20% → next slide
- Tap top 20% → previous slide

### Disable Scroll Snap (Desktop)
Scroll snap is mobile-only by default. Desktop users get smooth scroll.

## 📊 Data Source

Metrics come from `src/data/stablecoinData.ts`. Update this file with fresh data from the Python analysis:

```bash
# From project root
python stablecoin_analysis.py
# Then manually update stablecoinData.ts or automate the export
```

## 🔧 Customization

### Adding a New Slide
1. Create `src/components/slides/NewSlide.tsx`
2. Use `SlideShell` wrapper for safe areas
3. Import and add to `SLIDES` array in `page.tsx`

### Changing Slide Order
Reorder the `SLIDES` array in `page.tsx`.

## 📝 License

MIT
