import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import api from '../../services/api';
import { Compass, CheckCircle2, Circle, Sparkles, RefreshCw, ArrowRight, Info, AlertCircle } from 'lucide-react';

const CareerRecommendations = () => {
  const [recsData, setRecsData] = useState({ total_recommendations: 0, recommendations: [] });
  const [loading, setLoading] = useState(true);
  const [generating, setGenerating] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  const navigate = useNavigate();

  const fetchRecommendations = async () => {
    setLoading(true);
    try {
      const res = await api.get('/recommendations/my-recommendations');
      setRecsData(res.data);
    } catch (err) {
      setError('Failed to fetch recommendations.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchRecommendations();
  }, []);

  const handleGenerate = async () => {
    setGenerating(true);
    setError('');
    setSuccess('');
    try {
      const res = await api.post('/recommendations/generate');
      setRecsData(res.data);
      setSuccess('Career recommendations generated successfully based on your current skill profile!');
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to generate recommendations. Please extract your skills first.');
    } finally {
      setGenerating(false);
    }
  };

  const getScoreBadgeColor = (pct) => {
    if (pct >= 80) return { bg: '#f0fdf4', text: '#16a34a', border: '#bbf7d0' };
    if (pct >= 50) return { bg: '#eff6ff', text: '#2563eb', border: '#bfdbfe' };
    return { bg: '#fffbeb', text: '#d97706', border: '#fef08a' };
  };

  return (
    <div className="main-content">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '1rem', marginBottom: '2rem' }}>
        <div>
          <h1 style={{ fontSize: '1.75rem', fontWeight: 700, display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <Compass style={{ color: 'var(--primary)' }} /> AI Career Recommendations
          </h1>
          <p style={{ color: 'var(--text-secondary)' }}>
            Knowledge Graph powered match scores comparing your detected skills with industry career requirements.
          </p>
        </div>

        <button
          onClick={handleGenerate}
          className="btn btn-primary"
          disabled={generating}
        >
          {generating ? (
            <>
              <RefreshCw size={18} className="spin" /> Calculating Match Scores...
            </>
          ) : (
            <>
              <Sparkles size={18} /> Generate Recommendations
            </>
          )}
        </button>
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

      {loading ? (
        <p style={{ textAlign: 'center', padding: '2rem', color: 'var(--text-muted)' }}>Loading career recommendations...</p>
      ) : recsData.recommendations.length === 0 ? (
        <div className="card" style={{ textAlign: 'center', padding: '3rem 1.5rem' }}>
          <Compass size={48} style={{ color: 'var(--text-muted)', marginBottom: '1rem' }} />
          <h3 style={{ fontSize: '1.2rem', fontWeight: 700 }}>No recommendations generated yet</h3>
          <p style={{ color: 'var(--text-secondary)', fontSize: '0.9rem', marginTop: '0.5rem', marginBottom: '1.5rem' }}>
            Extract your resume skills first, then click 'Generate Recommendations' to rank suitable careers.
          </p>
          <button onClick={handleGenerate} className="btn btn-primary" disabled={generating}>
            Generate Now
          </button>
        </div>
      ) : (
        <div style={{ display: 'grid', gap: '1.5rem' }}>
          {recsData.recommendations.map((item, index) => {
            const badge = getScoreBadgeColor(item.match_percentage);
            return (
              <div key={index} className="card" style={{ padding: '1.75rem' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', flexWrap: 'wrap', gap: '1rem', marginBottom: '1rem' }}>
                  <div>
                    <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
                      <h2 style={{ fontSize: '1.35rem', fontWeight: 700 }}>{item.career_title}</h2>
                      <span className="role-tag" style={{ backgroundColor: '#f1f5f9', color: 'var(--text-secondary)', border: '1px solid var(--border)' }}>
                        {item.domain}
                      </span>
                    </div>
                    <p style={{ color: 'var(--text-secondary)', fontSize: '0.9rem', marginTop: '0.35rem' }}>
                      {item.description}
                    </p>
                  </div>

                  {/* Score Pill */}
                  <div style={{
                    padding: '0.5rem 1.25rem',
                    borderRadius: 'var(--radius-lg)',
                    backgroundColor: badge.bg,
                    border: `1px solid ${badge.border}`,
                    textAlign: 'center'
                  }}>
                    <div style={{ fontSize: '1.5rem', fontWeight: 800, color: badge.text, lineHeight: 1 }}>
                      {item.match_percentage}%
                    </div>
                    <div style={{ fontSize: '0.725rem', fontWeight: 700, color: badge.text, textTransform: 'uppercase', marginTop: '0.2rem' }}>
                      Match Score
                    </div>
                  </div>
                </div>

                {/* Progress Bar */}
                <div style={{ width: '100%', height: '8px', backgroundColor: '#e2e8f0', borderRadius: '4px', overflow: 'hidden', marginBottom: '1.25rem' }}>
                  <div style={{
                    width: `${item.match_percentage}%`,
                    height: '100%',
                    backgroundColor: badge.text,
                    transition: 'width 0.3s ease'
                  }} />
                </div>

                {/* Matching vs Missing Skills Grid */}
                <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))', gap: '1.25rem', marginBottom: '1.25rem' }}>
                  {/* Matching Skills */}
                  <div style={{ background: '#f0fdf4', padding: '1rem', borderRadius: 'var(--radius-md)', border: '1px solid #bbf7d0' }}>
                    <h4 style={{ fontSize: '0.9rem', fontWeight: 700, color: '#16a34a', marginBottom: '0.5rem', display: 'flex', alignItems: 'center', gap: '0.35rem' }}>
                      <CheckCircle2 size={16} /> Matching Skills ({item.matching_skills.length})
                    </h4>
                    <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.4rem' }}>
                      {item.matching_skills.length > 0 ? (
                        item.matching_skills.map((s, i) => (
                          <span key={i} style={{ fontSize: '0.8rem', fontWeight: 600, padding: '0.2rem 0.55rem', borderRadius: '4px', background: '#ffffff', color: '#15803d', border: '1px solid #86efac' }}>
                            ✓ {s}
                          </span>
                        ))
                      ) : (
                        <span style={{ fontSize: '0.825rem', color: '#15803d' }}>No required skills matched yet</span>
                      )}
                    </div>
                  </div>

                  {/* Missing Skills (Skill Gap) */}
                  <div style={{ background: '#fffbeb', padding: '1rem', borderRadius: 'var(--radius-md)', border: '1px solid #fef08a' }}>
                    <h4 style={{ fontSize: '0.9rem', fontWeight: 700, color: '#d97706', marginBottom: '0.5rem', display: 'flex', alignItems: 'center', gap: '0.35rem' }}>
                      <Circle size={16} /> Skill Gap / Missing ({item.missing_skills.length})
                    </h4>
                    <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.4rem' }}>
                      {item.missing_skills.length > 0 ? (
                        item.missing_skills.map((s, i) => (
                          <span key={i} style={{ fontSize: '0.8rem', fontWeight: 600, padding: '0.2rem 0.55rem', borderRadius: '4px', background: '#ffffff', color: '#b45309', border: '1px solid #fde047' }}>
                            ○ {s}
                          </span>
                        ))
                      ) : (
                        <span style={{ fontSize: '0.825rem', color: '#b45309' }}>No missing skills! You meet all core requirements.</span>
                      )}
                    </div>
                  </div>
                </div>

                {/* Explanation & Action Footer */}
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '1rem', paddingTop: '1rem', borderTop: '1px solid var(--border)' }}>
                  <div style={{ display: 'flex', alignItems: 'center', gap: '0.4rem', fontSize: '0.85rem', color: 'var(--text-secondary)' }}>
                    <Info size={16} style={{ color: 'var(--primary)' }} />
                    <span>{item.explanation}</span>
                  </div>

                  <button
                    onClick={() => navigate('/roadmap', { state: { careerTitle: item.career_title } })}
                    className="btn btn-outline btn-sm"
                  >
                    View Career Roadmap <ArrowRight size={14} />
                  </button>
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
};

export default CareerRecommendations;
