import React, { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';
import { LogIn, Shield, User, AlertCircle } from 'lucide-react';

const Login = () => {
  const [isAdminMode, setIsAdminMode] = useState(false);
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const { login } = useAuth();
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      const userData = await login(email, password);
      if (isAdminMode && userData.role !== 'admin') {
        setError('Acccess denied: Admin role required for Admin Portal.');
        setLoading(false);
        return;
      }
      
      if (userData.role === 'admin') {
        navigate('/admin/dashboard');
      } else {
        navigate('/dashboard');
      }
    } catch (err) {
      setError(err.response?.data?.detail || 'Invalid email or password. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ maxWidth: '440px', margin: '4rem auto 0 auto', width: '100%' }}>
      <div className="card" style={{ padding: '2rem' }}>
        <div style={{ textAlign: 'center', marginBottom: '1.5rem' }}>
          <div style={{ 
            width: '48px', 
            height: '48px', 
            borderRadius: '50%', 
            backgroundColor: isAdminMode ? '#f3e8ff' : '#eff6ff', 
            color: isAdminMode ? '#7c3aed' : '#2563eb',
            display: 'inline-flex',
            alignItems: 'center',
            justifyContent: 'center',
            marginBottom: '0.75rem'
          }}>
            {isAdminMode ? <Shield size={24} /> : <User size={24} />}
          </div>
          <h2 style={{ fontSize: '1.5rem', fontWeight: 700 }}>
            {isAdminMode ? 'Admin Portal Login' : 'SkillGraph Sign In'}
          </h2>
          <p style={{ color: 'var(--text-secondary)', fontSize: '0.875rem', marginTop: '0.25rem' }}>
            {isAdminMode ? 'Access System Management & Career Knowledge Graph' : 'Enter your credentials to access your career recommendations'}
          </p>
        </div>

        {/* Role Toggle Tabs */}
        <div style={{ display: 'flex', borderBottom: '1px solid var(--border)', marginBottom: '1.5rem' }}>
          <button
            type="button"
            onClick={() => { setIsAdminMode(false); setError(''); }}
            style={{
              flex: 1,
              padding: '0.6rem',
              border: 'none',
              background: 'none',
              fontWeight: 600,
              fontSize: '0.875rem',
              color: !isAdminMode ? 'var(--primary)' : 'var(--text-muted)',
              borderBottom: !isAdminMode ? '2px solid var(--primary)' : '2px solid transparent',
              cursor: 'pointer'
            }}
          >
            User Login
          </button>
          <button
            type="button"
            onClick={() => { setIsAdminMode(true); setError(''); }}
            style={{
              flex: 1,
              padding: '0.6rem',
              border: 'none',
              background: 'none',
              fontWeight: 600,
              fontSize: '0.875rem',
              color: isAdminMode ? '#7c3aed' : 'var(--text-muted)',
              borderBottom: isAdminMode ? '2px solid #7c3aed' : '2px solid transparent',
              cursor: 'pointer'
            }}
          >
            Admin Login
          </button>
        </div>

        {error && (
          <div className="alert alert-danger" style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <AlertCircle size={16} />
            <span>{error}</span>
          </div>
        )}

        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label className="form-label">Email Address</label>
            <input
              type="email"
              className="form-input"
              required
              placeholder={isAdminMode ? 'admin@skillgraph.com' : 'you@example.com'}
              value={email}
              onChange={(e) => setEmail(e.target.value)}
            />
          </div>

          <div className="form-group">
            <label className="form-label">Password</label>
            <input
              type="password"
              className="form-input"
              required
              placeholder="••••••••"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
            />
          </div>

          <button
            type="submit"
            className="btn btn-primary"
            disabled={loading}
            style={{ 
              width: '100%', 
              backgroundColor: isAdminMode ? '#7c3aed' : 'var(--primary)',
              marginTop: '0.5rem'
            }}
          >
            <LogIn size={18} />
            {loading ? 'Authenticating...' : isAdminMode ? 'Sign In as Admin' : 'Sign In'}
          </button>
        </form>

        {!isAdminMode && (
          <p style={{ textAlign: 'center', marginTop: '1.5rem', fontSize: '0.875rem', color: 'var(--text-secondary)' }}>
            Don't have an account? <Link to="/register">Create an account</Link>
          </p>
        )}
      </div>
    </div>
  );
};

export default Login;
