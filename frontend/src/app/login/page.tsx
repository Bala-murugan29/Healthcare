import { LoginForm } from "@/components/LoginForm";

export default function LoginPage() {
  return (
    <div style={{ minHeight: "100vh", display: "flex", flexDirection: "column", justifyContent: "center", padding: "48px 24px", maxWidth: "480px", margin: "0 auto" }}>
      <header style={{ textAlign: "center", marginBottom: "32px" }}>
        <h2 className="text-gradient" style={{ fontSize: "2.5rem", marginBottom: "8px" }}>
          Sign in to your account
        </h2>
        <p style={{ color: "var(--text-secondary)", fontSize: "1rem" }}>
          Or{' '}
          <a href="/register" style={{ color: "var(--accent-secondary)", textDecoration: "none", fontWeight: 600 }}>
            create a new account
          </a>
        </p>
      </header>

      <div className="glass-panel animate-fade-in" style={{ padding: "40px 32px" }}>
        <LoginForm />
      </div>
    </div>
  );
}
