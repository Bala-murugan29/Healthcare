"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";

export function LoginForm() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const router = useRouter();

  const handleLogin = async (e: React.FormEvent) => {
    e.preventDefault();
    setError("");
    try {
      const res = await fetch("http://localhost:5000/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password }),
      });
      const data = await res.json();
      if (res.ok) {
        localStorage.setItem("token", data.token);
        router.push("/");
      } else {
        setError(data.error || "Authentication failed");
      }
    } catch (err) {
      setError("Failed to establish secure connection.");
    }
  };

  return (
    <div style={{ display: "flex", flexDirection: "column", gap: "24px" }}>
      <header style={{ display: "flex", flexDirection: "column", alignItems: "center", textAlign: "center", gap: "8px" }}>
        <h1 className="text-gradient" style={{ fontSize: "2rem", marginBottom: "8px", textShadow: "0 0 15px var(--accent-glow)" }}>J.A.R.V.I.S. MED</h1>
        <p className="text-holographic" style={{ fontSize: "0.875rem", fontWeight: 600 }}>AUTHORIZED PERSONNEL ONLY</p>
      </header>

      {error && <div style={{ padding: "12px", fontSize: "0.875rem", color: "var(--danger)", backgroundColor: "rgba(255, 30, 0, 0.1)", border: "1px solid var(--danger)", borderRadius: "4px", textShadow: "0 0 5px var(--danger)" }}>{error}</div>}

      <form onSubmit={handleLogin} style={{ display: "flex", flexDirection: "column", gap: "20px" }}>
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
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
            <label className="input-label" htmlFor="password">Passcode</label>
            <a style={{ fontSize: "0.75rem", fontWeight: 600, color: "var(--accent-secondary)", textDecoration: "none", textTransform: "uppercase" }} href="#">Reset Passcode?</a>
          </div>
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

        <button type="submit" className="btn-primary" style={{ marginTop: "16px", width: "100%" }}>
          INITIALIZE PROTOCOL
        </button>
      </form>
    </div>
  );
}
