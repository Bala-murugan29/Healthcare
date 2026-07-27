"use client";

import React, { useState, useEffect } from "react";
import { useRouter } from "next/navigation";

export default function Home() {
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

  const handleSignOut = () => {
    localStorage.removeItem("token");
    router.push("/login");
  };

  if (isAuthChecking) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="spinner"></div>
      </div>
    );
  }

  return (
    <div className="animate-fade-in" style={{ padding: "20px 0" }}>
      <header style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "40px" }}>
        <div>
          <h1 className="text-gradient" style={{ fontSize: "3rem", marginBottom: "8px", textShadow: "0 0 15px var(--accent-glow)" }}>
            SYSTEM DASHBOARD
          </h1>
          <p className="text-holographic" style={{ fontSize: "1.2rem", fontWeight: 600 }}>
            STATUS: ONLINE | SECURITY: MAXIMUM
          </p>
        </div>
        <button onClick={handleSignOut} className="btn-secondary">
          TERMINATE SESSION
        </button>
      </header>

      <div style={{ display: "grid", gridTemplateColumns: "repeat(3, 1fr)", gap: "24px", marginBottom: "24px" }}>
        <div className="glass-panel" style={{ padding: "24px" }}>
          <h3 className="text-holographic" style={{ fontSize: "1rem", marginBottom: "16px" }}>Core Temperature</h3>
          <div style={{ fontSize: "3rem", fontWeight: 700, color: "var(--accent-secondary)", textShadow: "0 0 10px rgba(255, 215, 0, 0.5)" }}>
            98.6°F
          </div>
          <div style={{ marginTop: "10px", height: "4px", background: "rgba(255,255,255,0.1)", borderRadius: "2px", overflow: "hidden" }}>
            <div style={{ width: "70%", height: "100%", background: "var(--accent-secondary)", boxShadow: "0 0 10px var(--accent-secondary)" }}></div>
          </div>
        </div>

        <div className="glass-panel" style={{ padding: "24px" }}>
          <h3 className="text-holographic" style={{ fontSize: "1rem", marginBottom: "16px" }}>Heart Rate</h3>
          <div style={{ fontSize: "3rem", fontWeight: 700, color: "var(--accent-primary)", textShadow: "0 0 10px var(--accent-glow)" }}>
            72 BPM
          </div>
          <div style={{ marginTop: "10px", height: "4px", background: "rgba(255,255,255,0.1)", borderRadius: "2px", overflow: "hidden" }}>
             <div className="animate-pulse-glow" style={{ width: "50%", height: "100%", background: "var(--accent-primary)", boxShadow: "0 0 10px var(--accent-primary)" }}></div>
          </div>
        </div>

        <div className="glass-panel" style={{ padding: "24px" }}>
          <h3 className="text-holographic" style={{ fontSize: "1rem", marginBottom: "16px" }}>Neural Sync</h3>
          <div style={{ fontSize: "3rem", fontWeight: 700, color: "var(--accent-tertiary)", textShadow: "0 0 10px var(--accent-glow-blue)" }}>
            99.9%
          </div>
          <div style={{ marginTop: "10px", height: "4px", background: "rgba(255,255,255,0.1)", borderRadius: "2px", overflow: "hidden" }}>
             <div style={{ width: "99%", height: "100%", background: "var(--accent-tertiary)", boxShadow: "0 0 10px var(--accent-tertiary)" }}></div>
          </div>
        </div>
      </div>

      <div className="glass-panel" style={{ padding: "40px", minHeight: "400px", display: "flex", alignItems: "center", justifyContent: "center", flexDirection: "column" }}>
          <div className="spinner" style={{ width: "80px", height: "80px", borderWidth: "4px", marginBottom: "20px" }}></div>
          <h2 className="text-holographic" style={{ fontSize: "1.5rem" }}>ANALYZING BIOMETRICS...</h2>
          <p style={{ color: "var(--text-secondary)", marginTop: "10px" }}>Awaiting manual override for detailed analysis.</p>
      </div>

    </div>
  );
}
