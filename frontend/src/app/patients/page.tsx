"use client";

import React, { useState, useEffect } from "react";
import { useRouter } from "next/navigation";

export default function Patients() {
  const [isAuthChecking, setIsAuthChecking] = useState(true);
  const router = useRouter();

  useEffect(() => {
    const token = localStorage.getItem("token");
    if (!token) {
      router.push("/login");
    } else {
      setIsAuthChecking(false);
    }
  }, [router]);

  if (isAuthChecking) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="spinner"></div>
      </div>
    );
  }

  return (
    <div className="animate-fade-in" style={{ padding: "20px 0" }}>
      <header style={{ marginBottom: "40px" }}>
        <h1 className="text-gradient" style={{ fontSize: "2.5rem", marginBottom: "8px", textShadow: "0 0 15px var(--accent-glow)" }}>
          PATIENT DATABASE
        </h1>
        <p className="text-holographic" style={{ fontSize: "1rem", fontWeight: 600 }}>
          ACCESSING ENCRYPTED MEDICAL RECORDS...
        </p>
      </header>

      <div className="glass-panel" style={{ padding: "30px" }}>
        <div style={{ display: "flex", justifyContent: "space-between", borderBottom: "1px solid var(--glass-border)", paddingBottom: "15px", marginBottom: "20px" }}>
          <h2 className="text-holographic" style={{ margin: 0 }}>SUBJECT IDENTIFIER</h2>
          <h2 className="text-holographic" style={{ margin: 0 }}>STATUS</h2>
          <h2 className="text-holographic" style={{ margin: 0 }}>LAST SCAN</h2>
        </div>
        
        {/* Placeholder list */}
        {[1, 2, 3, 4, 5].map((i) => (
          <div key={i} style={{ 
            display: "flex", 
            justifyContent: "space-between", 
            padding: "15px 0", 
            borderBottom: "1px solid rgba(255, 30, 0, 0.1)",
            color: "var(--text-secondary)"
          }}>
            <span style={{ fontFamily: "monospace" }}>ID-7729-{i}</span>
            <span style={{ color: i % 2 === 0 ? "var(--warning)" : "var(--success)" }}>
              {i % 2 === 0 ? "ELEVATED RISK" : "NOMINAL"}
            </span>
            <span style={{ fontFamily: "monospace" }}>2026-07-23 10:{i}0:00</span>
          </div>
        ))}
      </div>
    </div>
  );
}
