'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { useState } from 'react';

export default function Navbar() {
  const pathname = usePathname();
  const [isOpen, setIsOpen] = useState(false);

  const navLinks = [
    { name: 'Dashboard', path: '/' },
    { name: 'Patient Records', path: '/patients' },
    { name: 'AI Assistant', path: '/chat' },
    { name: 'Risk Predictor', path: '/risk-prediction' },
  ];

  return (
    <nav className="glass-panel" style={{ margin: '20px', borderRadius: '12px' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '15px 30px' }}>
        
        {/* Brand */}
        <Link href="/" style={{ textDecoration: 'none', display: 'flex', alignItems: 'center', gap: '10px' }}>
          <div style={{
            width: '30px', height: '30px', borderRadius: '50%',
            background: 'var(--accent-tertiary)',
            boxShadow: '0 0 15px var(--accent-glow-blue)',
            display: 'flex', justifyContent: 'center', alignItems: 'center',
            color: 'var(--bg-dark)', fontWeight: 'bold', fontSize: '1rem'
          }}>J</div>
          <span className="text-holographic" style={{ fontSize: '1.5rem', fontWeight: 700, letterSpacing: '0.1em' }}>
            J.A.R.V.I.S. MED
          </span>
        </Link>

        {/* Desktop Links */}
        <div style={{ display: 'flex', gap: '20px' }}>
          {navLinks.map((link) => {
            const isActive = pathname === link.path;
            return (
              <Link 
                key={link.name} 
                href={link.path}
                style={{
                  textDecoration: 'none',
                  color: isActive ? 'var(--accent-primary)' : 'var(--text-secondary)',
                  textTransform: 'uppercase',
                  fontWeight: 600,
                  fontSize: '0.875rem',
                  letterSpacing: '0.1em',
                  padding: '5px 10px',
                  borderBottom: isActive ? '2px solid var(--accent-primary)' : '2px solid transparent',
                  transition: 'all 0.3s ease',
                  textShadow: isActive ? '0 0 8px var(--accent-glow)' : 'none',
                }}
              >
                {link.name}
              </Link>
            )
          })}
        </div>
        
        {/* Auth Buttons */}
        <div style={{ display: 'flex', gap: '10px' }}>
          <Link href="/login" style={{ textDecoration: 'none' }}>
            <button className="btn-secondary" style={{ padding: '8px 16px', fontSize: '0.8rem' }}>Log In</button>
          </Link>
          <Link href="/register" style={{ textDecoration: 'none' }}>
            <button className="btn-primary" style={{ padding: '8px 16px', fontSize: '0.8rem' }}>Sys Access</button>
          </Link>
        </div>
      </div>
    </nav>
  );
}
