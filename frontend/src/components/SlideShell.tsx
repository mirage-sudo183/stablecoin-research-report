"use client";

import { ReactNode } from "react";

interface SlideShellProps {
  children: ReactNode;
  className?: string;
  bg?: "black" | "dark" | "gradient" | "white";
}

const bgStyles = {
  black: "bg-black",
  dark: "bg-slate-900",
  gradient: "bg-gradient-to-b from-slate-900 to-black",
  white: "bg-white text-black",
};

export default function SlideShell({ children, className = "", bg = "black" }: SlideShellProps) {
  return (
    <section
      className={`
        snap-start
        min-h-[100dvh] h-[100dvh]
        w-full
        flex flex-col
        px-5 md:px-8 lg:px-12
        pt-20 md:pt-14 pb-6
        pb-safe
        overflow-hidden
        ${bgStyles[bg]}
        ${className}
      `}
      style={{
        paddingTop: `max(5rem, calc(env(safe-area-inset-top) + 4rem))`,
      }}
    >
      {children}
    </section>
  );
}

