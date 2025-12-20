import type { Metadata, Viewport } from "next";
import { Inter } from "next/font/google";
import { Analytics } from "@vercel/analytics/react";
import "./globals.css";

const inter = Inter({
  subsets: ["latin"],
  variable: "--font-inter",
  display: "swap",
});

export const metadata: Metadata = {
  title: "Stablecoin Wrapped 2025",
  description: "Your year in stablecoins - $309B market, +50% growth",
  keywords: ["stablecoin", "USDT", "USDC", "DeFi", "crypto", "2025", "wrapped"],
  authors: [{ name: "Stablecoin Research" }],
  openGraph: {
    title: "Stablecoin Wrapped 2025",
    description: "Your year in stablecoins - $309B market, +50% growth",
    type: "website",
  },
  twitter: {
    card: "summary_large_image",
    title: "Stablecoin Wrapped 2025",
    description: "Your year in stablecoins - $309B market, +50% growth",
  },
  appleWebApp: {
    capable: true,
    statusBarStyle: "black-translucent",
    title: "Stablecoin Wrapped",
  },
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  maximumScale: 1,
  userScalable: false,
  viewportFit: "cover",
  themeColor: "#000000",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" className={inter.variable}>
      <head>
        <meta name="apple-mobile-web-app-capable" content="yes" />
        <meta name="mobile-web-app-capable" content="yes" />
      </head>
      <body className={`${inter.className} antialiased bg-black text-white overflow-hidden`}>
        {children}
        <Analytics />
      </body>
    </html>
  );
}
