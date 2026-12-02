import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import api from '../../services/api';
import { Shield, Users, FileText, Award, Briefcase, Activity, CheckCircle, AlertCircle, ArrowRight } from 'lucide-react';

const AdminDashboard = () => {
  const [stats, setStats] = useState(null);
  const [logs, setLogs] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const fetchData = async () => {
    setLoading(true);
    try {
      const [statsRes, logsRes] = await Promise.all([
        api.get('/admin/statistics'),
        api.get('/admin/activity')
      ]);
      setStats(statsRes.data);
      setLogs(logsRes.data);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to load admin dashboard statistics.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData();
  }, []);

  if (loading) {
    return <div className="main-content"><p style={{ textAlign: 'center', padding: '3rem', color: 'var(--text-muted)' }}>Loading Admin Portal...</p></div>;
  }

  return (
    <div className="main-content">
      {/* Header */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '2rem', flexWrap: 'wrap', gap: '1rem' }}>
        <div>
          <h1 style={{ fontSize: '1.75rem', fontWeight: 700, display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <Shield style={{ color: '#7c3aed' }} /> Admin Portal Overview
          </h1>
          <p style={{ color: 'var(--text-secondary)' }}>
            System activity logging, user management, knowledge graph settings, and service health.
          </p>
        </div>

        <div style={{ display: 'flex', gap: '0.75rem' }}>
          <Link to="/admin/users" className="btn btn-outline btn-sm">
            <Users size={14} /> Manage Users
          </Link>
          <Link to="/admin/careers" className="btn btn-primary btn-sm" style={{ backgroundColor: '#7c3aed' }}>
            <Briefcase size={14} /> Manage Careers
          </Link>
        </div>
      </div>

      {error && (
        <div className="alert alert-danger" style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          <AlertCircle size={16} />
          <span>{error}</span>
        </div>
      )}

      {/* Stats Grid */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '1.25rem', marginBottom: '2rem' }}>
        <div className="card" style={{ display: 'flex', alignItems: 'center', gap: '1rem', margin: 0 }}>
          <div style={{ padding: '0.85rem', borderRadius: 'var(--radius-md)', backgroundColor: '#f3e8ff', color: '#7c3aed' }}>
            <Users size={24} />
          </div>
          <div>
            <div style={{ fontSize: '0.85rem', color: 'var(--text-secondary)', fontWeight: 500 }}>Total Users</div>
            <div style={{ fontSize: '1.35rem', fontWeight: 800 }}>{stats?.total_users || 0}</div>
          </div>
        </div>

        <div className="card" style={{ display: 'flex', alignItems: 'center', gap: '1rem', margin: 0 }}>
          <div style={{ padding: '0.85rem', borderRadius: 'var(--radius-md)', backgroundColor: '#eff6ff', color: 'var(--primary)' }}>
            <FileText size={24} />
          </div>
          <div>
            <div style={{ fontSize: '0.85rem', color: 'var(--text-secondary)', fontWeight: 500 }}>Total Resumes</div>
            <div style={{ fontSize: '1.35rem', fontWeight: 800 }}>{stats?.total_resumes || 0}</div>
          </div>
        </div>

        <div className="card" style={{ display: 'flex', alignItems: 'center', gap: '1rem', margin: 0 }}>
          <div style={{ padding: '0.85rem', borderRadius: 'var(--radius-md)', backgroundColor: '#f0fdf4', color: 'var(--success)' }}>
            <Award size={24} />
          </div>
          <div>
            <div style={{ fontSize: '0.85rem', color: 'var(--text-secondary)', fontWeight: 500 }}>Canonical Skills</div>
            <div style={{ fontSize: '1.35rem', fontWeight: 800 }}>{stats?.total_skills || 0}</div>
          </div>
        </div>

        <div className="card" style={{ display: 'flex', alignItems: 'center', gap: '1rem', margin: 0 }}>
          <div style={{ padding: '0.85rem', borderRadius: 'var(--radius-md)', backgroundColor: '#fffbeb', color: 'var(--warning)' }}>
            <Briefcase size={24} />
          </div>
          <div>
            <div style={{ fontSize: '0.85rem', color: 'var(--text-secondary)', fontWeight: 500 }}>Graph Careers</div>
            <div style={{ fontSize: '1.35rem', fontWeight: 800 }}>{stats?.total_careers || 0}</div>
          </div>
        </div>
      </div>

      {/* Activity Logs Table */}
      <div className="card">
        <h3 style={{ fontSize: '1.2rem', fontWeight: 700, marginBottom: '1rem', display: 'flex', alignItems: 'center', gap: '0.4rem' }}>
          <Activity size={18} style={{ color: '#7c3aed' }} /> Recent System Activity Logs
        </h3>

        {logs.length === 0 ? (
          <p style={{ color: 'var(--text-muted)', fontSize: '0.9rem' }}>No system logs recorded yet.</p>
        ) : (
          <div style={{ overflowX: 'auto' }}>
            <table style={{ width: '100%', borderCollapse: 'collapse', fontSize: '0.875rem' }}>
              <thead>
                <tr style={{ borderBottom: '2px solid var(--border)', textAlign: 'left' }}>
                  <th style={{ padding: '0.75rem' }}>Timestamp</th>
                  <th style={{ padding: '0.75rem' }}>User Email</th>
                  <th style={{ padding: '0.75rem' }}>Action Event</th>
                  <th style={{ padding: '0.75rem' }}>Details</th>
                </tr>
              </thead>
              <tbody>
                {logs.slice(0, 15).map((log, idx) => (
                  <tr key={idx} style={{ borderBottom: '1px solid var(--border)' }}>
                    <td style={{ padding: '0.75rem', color: 'var(--text-secondary)', whiteSpace: 'nowrap' }}>
                      {log.timestamp ? new Date(log.timestamp).toLocaleString() : 'N/A'}
                    </td>
                    <td style={{ padding: '0.75rem', fontWeight: 600 }}>{log.email}</td>
                    <td style={{ padding: '0.75rem' }}>
                      <span className="role-tag" style={{ backgroundColor: '#f1f5f9', color: 'var(--text-primary)', border: '1px solid var(--border)' }}>
                        {log.action}
                      </span>
                    </td>
                    <td style={{ padding: '0.75rem', color: 'var(--text-secondary)' }}>{log.details}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
};

export default AdminDashboard;
