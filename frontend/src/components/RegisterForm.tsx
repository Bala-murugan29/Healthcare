"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";

export function RegisterForm() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");
  const router = useRouter();

  const handleRegister = async (e: React.FormEvent) => {
    e.preventDefault();
    setError("");
    setSuccess("");
    
    if (password !== confirmPassword) {
      setError("Passcodes do not match. Verification failed.");
      return;
    }
    
    try {
      const res = await fetch("http://localhost:5000/register", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password }),
      });
      const data = await res.json();
      if (res.ok) {
        setSuccess("Clearance granted. Initializing login sequence...");
        setTimeout(() => router.push("/login"), 2000);
      } else {
        setError(data.error || "Registration failed");
      }
    } catch (err) {
      setError("Failed to establish secure connection.");
    }
  };

  return (
    <div style={{ display: "flex", flexDirection: "column", gap: "24px" }}>
      <header style={{ display: "flex", flexDirection: "column", alignItems: "center", textAlign: "center", gap: "8px" }}>
        <h1 className="text-gradient" style={{ fontSize: "2rem", marginBottom: "8px", textShadow: "0 0 15px var(--accent-glow)" }}>J.A.R.V.I.S. MED</h1>
        <p className="text-holographic" style={{ fontSize: "0.875rem", fontWeight: 600 }}>NEW PERSONNEL CLEARANCE</p>
      </header>

      {error && <div style={{ padding: "12px", fontSize: "0.875rem", color: "var(--danger)", backgroundColor: "rgba(255, 30, 0, 0.1)", border: "1px solid var(--danger)", borderRadius: "4px", textShadow: "0 0 5px var(--danger)" }}>{error}</div>}
      {success && <div style={{ padding: "12px", fontSize: "0.875rem", color: "var(--success)", backgroundColor: "rgba(0, 240, 255, 0.1)", border: "1px solid var(--success)", borderRadius: "4px", textShadow: "0 0 5px var(--success)" }}>{success}</div>}

      <form onSubmit={handleRegister} style={{ display: "flex", flexDirection: "column", gap: "20px" }}>
        <div className="input-group">
          <label className="input-label" htmlFor="email">Identity Marker (Email)</label>
          <input
            id="email"
            type="email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            className="input-field"
            placeholder="stark@avengers.org"
            required
          />
        </div>

        <div className="input-group">
          <label className="input-label" htmlFor="password">Passcode</label>
          <input
            id="password"
            type="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            className="input-field"
            placeholder="••••••••"
            required
          />
        </div>

        <div className="input-group">
          <label className="input-label" htmlFor="confirm-password">Verify Passcode</label>
          <input
            id="confirm-password"
            type="password"
            value={confirmPassword}
            onChange={(e) => setConfirmPassword(e.target.value)}
            className="input-field"
            placeholder="••••••••"
            required
          />
        </div>

        <button type="submit" className="btn-primary" style={{ marginTop: "16px", width: "100%" }}>
          REQUEST CLEARANCE
        </button>
      </form>
    </div>
  );
}
