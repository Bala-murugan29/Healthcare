"use client";

import React, { useEffect, useState } from "react";

interface Props {
  score: number | null;
  category: string | null;
  isLoading: boolean;
}

export default function RiskResults({ score, category, isLoading }: Props) {
  const [displayScore, setDisplayScore] = useState(0);

  useEffect(() => {
    if (score !== null) {
      let start = 0;
      const duration = 1500;
      const stepTime = Math.abs(Math.floor(duration / (score || 1)));
      
      const timer = setInterval(() => {
        start += 1;
        setDisplayScore(start);
        if (start >= Math.floor(score)) {
          clearInterval(timer);
          setDisplayScore(Math.round(score));
        }
      }, stepTime);

      return () => clearInterval(timer);
    } else {
      setDisplayScore(0);
    }
  }, [score]);

  // Determine color based on category
  let ringColor = "var(--text-muted)";
  let glowColor = "rgba(107, 112, 131, 0.2)";
  if (category === "Low") {
    ringColor = "var(--success)"; // JARVIS blue
    glowColor = "rgba(0, 240, 255, 0.4)";
  } else if (category === "Moderate") {
    ringColor = "var(--warning)"; // Gold
    glowColor = "rgba(255, 215, 0, 0.4)";
  } else if (category === "High") {
    ringColor = "var(--danger)"; // Glowing Red
    glowColor = "rgba(255, 30, 0, 0.4)";
  }

  const radius = 60;
  const circumference = 2 * Math.PI * radius;
  const strokeDashoffset = score !== null ? circumference - (score / 100) * circumference : circumference;

  return (
    <div className="glass-panel" style={{ padding: "32px", display: "flex", flexDirection: "column", alignItems: "center", textAlign: "center", position: "relative", minHeight: "350px", justifyContent: "center" }}>
      <div style={{ position: "absolute", top: "0", left: "0", right: "0", height: "20px", background: "repeating-linear-gradient(45deg, transparent, transparent 10px, rgba(0, 240, 255, 0.1) 10px, rgba(0, 240, 255, 0.1) 20px)" }}></div>
      <h2 className="text-holographic" style={{ fontSize: "1.5rem", marginBottom: "24px", position: "absolute", top: "32px", textTransform: "uppercase" }}>Analysis Core</h2>

      {isLoading ? (
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: "16px" }}>
          <div className="spinner" style={{ width: "60px", height: "60px", borderWidth: "3px" }}></div>
          <p className="text-holographic" style={{ fontSize: "0.875rem", textTransform: "uppercase", letterSpacing: "0.1em" }}>Processing biometrics...</p>
        </div>
      ) : score !== null ? (
        <div className="animate-fade-in" style={{ display: "flex", flexDirection: "column", alignItems: "center", marginTop: "40px" }}>
          <div style={{ position: "relative", width: "160px", height: "160px", marginBottom: "24px", display: "flex", alignItems: "center", justifyContent: "center" }}>
            
            {/* SVG Circle */}
            <svg width="160" height="160" style={{ position: "absolute", top: 0, left: 0, transform: "rotate(-90deg)", filter: `drop-shadow(0 0 15px ${glowColor})` }}>
              {/* Outer decorative ring */}
              <circle
                cx="80"
                cy="80"
                r={72}
                stroke="rgba(255,255,255,0.05)"
                strokeWidth="1"
                fill="none"
                strokeDasharray="4 4"
              />
              <circle
                cx="80"
                cy="80"
                r={radius}
                stroke="var(--glass-border)"
                strokeWidth="8"
                fill="none"
              />
              <circle
                cx="80"
                cy="80"
                r={radius}
                stroke={ringColor}
                strokeWidth="8"
                fill="none"
                strokeDasharray={circumference}
                strokeDashoffset={strokeDashoffset}
                strokeLinecap="round"
                style={{ transition: "stroke-dashoffset 1.5s cubic-bezier(0.4, 0, 0.2, 1)", filter: `drop-shadow(0 0 8px ${ringColor})` }}
              />
            </svg>
            
            <div style={{ display: "flex", flexDirection: "column", alignItems: "center", zIndex: 10 }}>
              <span style={{ fontSize: "3rem", fontWeight: "bold", fontFamily: "var(--font-space-grotesk), monospace", color: ringColor, lineHeight: "1", textShadow: `0 0 10px ${glowColor}` }}>
                {displayScore}
              </span>
            </div>
          </div>
          
          <h3 style={{ fontSize: "1.25rem", color: ringColor, marginBottom: "8px", textTransform: "uppercase", letterSpacing: "0.1em", textShadow: `0 0 10px ${glowColor}` }}>
            {category} Risk
          </h3>
          <p style={{ color: "var(--text-secondary)", fontSize: "0.8rem", maxWidth: "250px", textTransform: "uppercase", fontFamily: "monospace" }}>
            J.A.R.V.I.S. DIAGNOSTIC: {category?.toUpperCase()} PROBABILITY OF ADVERSE HEALTH EVENTS.
          </p>
        </div>
      ) : (
        <div style={{ color: "var(--accent-tertiary)", marginTop: "40px", opacity: 0.5 }}>
          <svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1" strokeLinecap="round" strokeLinejoin="round" style={{ marginBottom: "16px", filter: "drop-shadow(0 0 10px var(--accent-glow-blue))" }}>
            <path d="M22 12h-4l-3 9L9 3l-3 9H2" />
          </svg>
          <p style={{ fontFamily: "monospace", textTransform: "uppercase" }}>System idle. Awaiting biometric input.</p>
        </div>
      )}
    </div>
  );
}
