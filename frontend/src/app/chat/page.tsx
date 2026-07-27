"use client";

import React, { useState, useEffect } from "react";
import { useRouter } from "next/navigation";
import ChatInterface from "@/components/ChatInterface";

export default function ChatPage() {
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
      <header style={{ marginBottom: "20px" }}>
        <h1 className="text-gradient" style={{ fontSize: "2.5rem", marginBottom: "8px", textShadow: "0 0 15px var(--accent-glow)" }}>
          J.A.R.V.I.S. MEDICAL ASSISTANT
        </h1>
        <p className="text-holographic" style={{ fontSize: "1rem", fontWeight: 600 }}>
          ESTABLISHING NEURAL LINK...
        </p>
      </header>

      <div style={{ maxWidth: "800px", margin: "0 auto" }}>
        <ChatInterface 
          userProfile={null} 
          prediction={null} 
          disabled={false}
        />
      </div>
    </div>
  );
}
