import React, { useState, useEffect } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import api from '../../services/api';
import { useAuth } from '../../context/AuthContext';
import { FileText, Award, Compass, MapPin, CheckCircle2, ArrowRight, AlertCircle } from 'lucide-react';

const UserDashboard = () => {
  const { user } = useAuth();
  const navigate = useNavigate();

  const [dashData, setDashData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  const fetchDashboard = async () => {
    setLoading(true);
    try {
      const res = await api.get('/dashboard/summary');
      setDashData(res.data);
    } catch (err) {
      setError('Failed to load dashboard summary.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchDashboard();
  }, []);

  if (loading) {
    return <div className="main-content"><p style={{ textAlign: 'center', padding: '3rem', color: 'var(--text-muted)' }}>Loading user dashboard...</p></div>;
  }

  const profile = dashData?.profile || {};
  const resume = dashData?.resume_status;
  const skills = dashData?.skills_summary || [];
  const topRecs = dashData?.top_recommendations || [];
  const activeRoadmap = dashData?.active_roadmap;

  return (
    <div className="main-content">
      {/* Welcome Banner */}
      <div style={{ marginBottom: '2rem' }}>
        <h1 style={{ fontSize: '1.75rem', fontWeight: 700 }}>Welcome back, {profile.name || user?.name}!</h1>
        <p style={{ color: 'var(--text-secondary)' }}>
          SkillGraph Career Portal — Upload your resume, view extracted skills, track roadmap progress, and build your resume.
        </p>
      </div>

      {error && (
        <div className="alert alert-danger" style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          <AlertCircle size={16} />
          <span>{error}</span>
        </div>
      )}

      {success && (
        <div className="alert alert-success" style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          <CheckCircle2 size={16} />
          <span>{success}</span>
        </div>
      )}

      {/* 4 Quick Stat Cards with Custom Pastel Color Palette */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))', gap: '1.25rem', marginBottom: '2rem' }}>
        {/* Card 1: Resume - Soft Pastel Green */}
        <div className="card stat-card-green" style={{ display: 'flex', alignItems: 'center', gap: '1rem', margin: 0 }}>
          <div className="icon-box" style={{ padding: '0.85rem', borderRadius: 'var(--radius-md)' }}>
            <FileText size={24} />
          </div>
          <div>
            <div style={{ fontSize: '0.875rem', color: 'var(--text-secondary)', fontWeight: 600 }}>Resume Status</div>
            <div style={{ fontSize: '1.1rem', fontWeight: 800, color: 'var(--pastel-green-dark)' }}>
              {resume ? 'Uploaded' : 'Not Uploaded'}
            </div>
            {resume && (
              <div style={{ fontSize: '0.75rem', color: 'var(--text-secondary)' }}>{resume.original_filename}</div>
            )}
          </div>
        </div>

        {/* Card 2: Detected Skills - Soft Pastel Cyan */}
        <div className="card stat-card-cyan" style={{ display: 'flex', alignItems: 'center', gap: '1rem', margin: 0 }}>
          <div className="icon-box" style={{ padding: '0.85rem', borderRadius: 'var(--radius-md)' }}>
            <Award size={24} />
          </div>
          <div>
            <div style={{ fontSize: '0.875rem', color: 'var(--text-secondary)', fontWeight: 600 }}>Detected Skills</div>
            <div style={{ fontSize: '1.1rem', fontWeight: 800, color: 'var(--pastel-cyan-dark)' }}>{skills.length} Skills</div>
          </div>
        </div>

        {/* Card 3: Top Recommendation - Soft Pastel Blue */}
        <div className="card stat-card-blue" style={{ display: 'flex', alignItems: 'center', gap: '1rem', margin: 0 }}>
          <div className="icon-box" style={{ padding: '0.85rem', borderRadius: 'var(--radius-md)' }}>
            <Compass size={24} />
          </div>
          <div>
            <div style={{ fontSize: '0.875rem', color: 'var(--text-secondary)', fontWeight: 600 }}>Top Recommended Role</div>
            <div style={{ fontSize: '1.1rem', fontWeight: 800, color: 'var(--pastel-blue-dark)' }}>
              {topRecs.length > 0 ? `${topRecs[0].career_title} (${topRecs[0].match_percentage}%)` : 'Pending Skills'}
            </div>
          </div>
        </div>

        {/* Card 4: Roadmap Progress - Soft Pastel Warm Sand */}
        <div className="card stat-card-sand" style={{ display: 'flex', alignItems: 'center', gap: '1rem', margin: 0 }}>
          <div className="icon-box" style={{ padding: '0.85rem', borderRadius: 'var(--radius-md)' }}>
            <MapPin size={24} />
          </div>
          <div>
            <div style={{ fontSize: '0.875rem', color: 'var(--text-secondary)', fontWeight: 600 }}>Roadmap Completion</div>
            <div style={{ fontSize: '1.1rem', fontWeight: 800, color: 'var(--pastel-sand-dark)' }}>
              {activeRoadmap ? `${activeRoadmap.overall_percentage}%` : '0%'}
            </div>
          </div>
        </div>
      </div>

      {/* Main Grid: Left Column (Skills), Right Column (Recommendations & Roadmap) */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(320px, 1fr))', gap: '1.5rem' }}>
        
        {/* Left Column */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
          {/* Detected Skills Overview Grid */}
          <div className="card" style={{ margin: 0 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
              <h3 style={{ fontSize: '1.2rem', fontWeight: 700, display: 'flex', alignItems: 'center', gap: '0.4rem' }}>
                <Award size={18} style={{ color: '#7c3aed' }} /> Dynamic Detected Skills ({skills.length})
              </h3>
              <Link to="/skills" className="btn btn-outline btn-sm">
                Manage Skills <ArrowRight size={14} />
              </Link>
            </div>

            {skills.length === 0 ? (
              <p style={{ color: 'var(--text-muted)', fontSize: '0.9rem' }}>No skills extracted yet. Please upload a resume to extract your skill profile.</p>
            ) : (
              <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.4rem' }}>
                {skills.slice(0, 20).map((s, idx) => (
                  <span key={idx} style={{ fontSize: '0.8rem', fontWeight: 600, padding: '0.25rem 0.6rem', borderRadius: 'var(--radius-sm)', backgroundColor: '#eff6ff', color: 'var(--primary)', border: '1px solid #bfdbfe' }}>
                    {s.normalized_skill}
                  </span>
                ))}
                {skills.length > 20 && (
                  <span style={{ fontSize: '0.8rem', fontWeight: 600, padding: '0.25rem 0.6rem', borderRadius: 'var(--radius-sm)', backgroundColor: '#f1f5f9', color: 'var(--text-secondary)' }}>
                    +{skills.length - 20} more
                  </span>
                )}
              </div>
            )}
          </div>
        </div>

        {/* Right Column */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
          {/* Top Career Recommendations Summary */}
          <div className="card" style={{ margin: 0 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
              <h3 style={{ fontSize: '1.2rem', fontWeight: 700, display: 'flex', alignItems: 'center', gap: '0.4rem' }}>
                <Compass size={18} style={{ color: 'var(--warning)' }} /> Recommended Careers
              </h3>
              <Link to="/recommendations" className="btn btn-outline btn-sm">
                View All <ArrowRight size={14} />
              </Link>
            </div>

            {topRecs.length === 0 ? (
              <p style={{ color: 'var(--text-muted)', fontSize: '0.9rem' }}>No recommendations generated yet. Extract your skills to see career matches.</p>
            ) : (
              <div style={{ display: 'grid', gap: '1rem' }}>
                {topRecs.map((rec, idx) => (
                  <div key={idx} style={{ padding: '0.85rem 1rem', background: '#f8fafc', borderRadius: 'var(--radius-md)', border: '1px solid var(--border)' }}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.35rem' }}>
                      <strong style={{ fontSize: '1rem', color: 'var(--text-primary)' }}>{rec.career_title}</strong>
                      <span style={{ fontSize: '0.9rem', fontWeight: 800, color: rec.match_percentage >= 80 ? 'var(--success)' : 'var(--primary)' }}>
                        {rec.match_percentage}% Match
                      </span>
                    </div>

                    <div style={{ display: 'flex', gap: '0.4rem', flexWrap: 'wrap', marginTop: '0.4rem' }}>
                      {rec.matching_skills.slice(0, 3).map((ms, i) => (
                        <span key={i} style={{ fontSize: '0.725rem', fontWeight: 600, color: '#15803d', background: '#f0fdf4', padding: '0.15rem 0.4rem', borderRadius: '4px' }}>
                          ✓ {ms}
                        </span>
                      ))}
                      {rec.missing_skills.slice(0, 2).map((ms, i) => (
                        <span key={i} style={{ fontSize: '0.725rem', fontWeight: 600, color: '#b45309', background: '#fffbeb', padding: '0.15rem 0.4rem', borderRadius: '4px' }}>
                          ○ {ms}
                        </span>
                      ))}
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>

          {/* Active Roadmap Progress Summary */}
          {activeRoadmap && (
            <div className="card" style={{ margin: 0 }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
                <h3 style={{ fontSize: '1.2rem', fontWeight: 700, display: 'flex', alignItems: 'center', gap: '0.4rem' }}>
                  <MapPin size={18} style={{ color: '#0891b2' }} /> Learning Roadmap Summary
                </h3>
                <Link to="/roadmap" state={{ careerTitle: activeRoadmap.career_title }} className="btn btn-outline btn-sm">
                  Go to Roadmap <ArrowRight size={14} />
                </Link>
              </div>

              <div style={{ fontSize: '0.95rem', fontWeight: 700, marginBottom: '0.5rem' }}>
                {activeRoadmap.career_title} ({activeRoadmap.overall_percentage}% Completed)
              </div>
              <div style={{ width: '100%', height: '8px', backgroundColor: '#e2e8f0', borderRadius: '4px', overflow: 'hidden', marginBottom: '0.85rem' }}>
                <div style={{ width: `${activeRoadmap.overall_percentage}%`, height: '100%', backgroundColor: '#0891b2' }} />
              </div>
              <div style={{ fontSize: '0.85rem', color: 'var(--text-secondary)' }}>
                <strong>Current Focus:</strong> {activeRoadmap.current_topic}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default UserDashboard;
