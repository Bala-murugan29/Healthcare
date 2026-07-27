"use client";

import React, { useState, useEffect } from "react";
import { useRouter } from "next/navigation";
import RiskPredictor, { FormData } from "@/components/RiskPredictor";
import RiskResults from "@/components/RiskResults";

export default function RiskPredictionPage() {
  const [score, setScore] = useState<number | null>(null);
  const [category, setCategory] = useState<string | null>(null);
  const [isLoading, setIsLoading] = useState(false);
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

  const handlePredict = async (data: FormData) => {
    setIsLoading(true);
    setScore(null);
    setCategory(null);

    try {
      const response = await fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data),
      });

      const result = await response.json();
      if (result.status === "success") {
        setScore(result.risk_score);
        setCategory(result.risk_category);
      } else {
        alert("Prediction failed: " + result.error);
      }
    } catch (error) {
      alert("Network error. Make sure the backend is running.");
    } finally {
      setIsLoading(false);
    }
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
      <header style={{ marginBottom: "40px" }}>
        <h1 className="text-gradient" style={{ fontSize: "2.5rem", marginBottom: "8px", textShadow: "0 0 15px var(--accent-glow)" }}>
          RISK ANALYSIS PROTOCOL
        </h1>
        <p className="text-holographic" style={{ fontSize: "1rem", fontWeight: 600 }}>
          INPUT BIOMETRICS FOR MACHINE LEARNING EVALUATION
        </p>
      </header>

      <div style={{ display: "grid", gridTemplateColumns: "1fr", gap: "32px", alignItems: "start" }}>
        <div style={{ display: "grid", gridTemplateColumns: "1.5fr 1fr", gap: "32px" }}>
          <div>
            <RiskPredictor onSubmit={handlePredict} isLoading={isLoading} />
          </div>
          <div>
            <RiskResults score={score} category={category} isLoading={isLoading} />
          </div>
        </div>
      </div>
    </div>
  );
}
