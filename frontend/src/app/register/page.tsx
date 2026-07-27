import { RegisterForm } from "@/components/RegisterForm";

export default function RegisterPage() {
  return (
    <div style={{ minHeight: "100vh", display: "flex", flexDirection: "column", justifyContent: "center", padding: "48px 24px", maxWidth: "480px", margin: "0 auto" }}>
      <header style={{ textAlign: "center", marginBottom: "32px" }}>
        <h2 className="text-gradient" style={{ fontSize: "2.5rem", marginBottom: "8px" }}>
          Create a new account
        </h2>
        <p style={{ color: "var(--text-secondary)", fontSize: "1rem" }}>
          Already have an account?{' '}
          <a href="/login" style={{ color: "var(--accent-secondary)", textDecoration: "none", fontWeight: 600 }}>
            Sign in
          </a>
        </p>
      </header>

      <div className="glass-panel animate-fade-in" style={{ padding: "40px 32px" }}>
        <RegisterForm />
      </div>
    </div>
  );
}
