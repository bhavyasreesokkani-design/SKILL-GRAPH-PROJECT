import React, { useState, useEffect } from 'react';
import api from '../../services/api';
import { Briefcase, Plus, Trash2, CheckCircle, AlertCircle } from 'lucide-react';

const AdminCareers = () => {
  const [careers, setCareers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [title, setTitle] = useState('');
  const [domain, setDomain] = useState('Technology');
  const [description, setDescription] = useState('');
  const [reqSkills, setReqSkills] = useState('');
  const [optSkills, setOptSkills] = useState('');
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  const fetchCareers = async () => {
    setLoading(true);
    try {
      const res = await api.get('/careers');
      setCareers(res.data);
    } catch (err) {
      setError('Failed to fetch careers.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchCareers();
  }, []);

  const handleAddCareer = async (e) => {
    e.preventDefault();
    if (!title.trim() || !description.trim()) {
      setError('Title and description are required.');
      return;
    }

    const required_skills = reqSkills.split(',').map(s => s.strip()).filter(Boolean);
    const optional_skills = optSkills.split(',').map(s => s.strip()).filter(Boolean);

    setError('');
    setSuccess('');
    try {
      await api.post('/admin/careers', {
        title: title.trim(),
        domain: domain.trim(),
        description: description.trim(),
        required_skills,
        optional_skills
      });
      setSuccess(`New career path '${title.trim()}' added successfully!`);
      setTitle('');
      setDescription('');
      setReqSkills('');
      setOptSkills('');
      fetchCareers();
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to add career path.');
    }
  };

  const handleDeleteCareer = async (careerTitle) => {
    if (!window.confirm(`Are you sure you want to delete career path '${careerTitle}'?`)) return;
    setError('');
    setSuccess('');
    try {
      await api.delete(`/admin/careers/${encodeURIComponent(careerTitle)}`);
      setSuccess(`Career '${careerTitle}' deleted.`);
      fetchCareers();
    } catch (err) {
      setError('Failed to delete career.');
    }
  };

  return (
    <div className="main-content">
      <div style={{ marginBottom: '2rem' }}>
        <h1 style={{ fontSize: '1.75rem', fontWeight: 700, display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          <Briefcase style={{ color: '#7c3aed' }} /> Career Path & Skill Requirement Management
        </h1>
        <p style={{ color: 'var(--text-secondary)' }}>
          Define industry career nodes, skill prerequisites, and graph relationship metadata.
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
          <CheckCircle size={16} />
          <span>{success}</span>
        </div>
      )}

      {/* Add New Career Form */}
      <div className="card" style={{ marginBottom: '2rem' }}>
        <h3 style={{ fontSize: '1.15rem', fontWeight: 700, marginBottom: '1rem' }}>Add New Career Path</h3>

        <form onSubmit={handleAddCareer}>
          <div style={{ display: 'grid', gridTemplateColumns: '2fr 1fr', gap: '1rem' }}>
            <div className="form-group">
              <label className="form-label">Career Title</label>
              <input type="text" className="form-input" required placeholder="e.g. Cloud Security Specialist" value={title} onChange={(e) => setTitle(e.target.value)} />
            </div>
            <div className="form-group">
              <label className="form-label">Domain</label>
              <input type="text" className="form-input" placeholder="e.g. Cybersecurity" value={domain} onChange={(e) => setDomain(e.target.value)} />
            </div>
          </div>

          <div className="form-group">
            <label className="form-label">Career Description</label>
            <textarea className="form-textarea" rows="2" required placeholder="Detailed role responsibilities and scope..." value={description} onChange={(e) => setDescription(e.target.value)} />
          </div>

          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem' }}>
            <div className="form-group">
              <label className="form-label">Required Skills (Comma separated)</label>
              <input type="text" className="form-input" placeholder="Python, Docker, Linux, AWS" value={reqSkills} onChange={(e) => setReqSkills(e.target.value)} />
            </div>
            <div className="form-group">
              <label className="form-label">Optional Skills (Comma separated)</label>
              <input type="text" className="form-input" placeholder="Kubernetes, Terraform, Go" value={optSkills} onChange={(e) => setOptSkills(e.target.value)} />
            </div>
          </div>

          <button type="submit" className="btn btn-primary" style={{ backgroundColor: '#7c3aed' }}>
            <Plus size={16} /> Create Career Node
          </button>
        </form>
      </div>

      {/* Careers Catalog List */}
      <div className="card">
        <h3 style={{ fontSize: '1.15rem', fontWeight: 700, marginBottom: '1rem' }}>Existing Career Catalog ({careers.length})</h3>

        {loading ? (
          <p style={{ textAlign: 'center', padding: '2rem', color: 'var(--text-muted)' }}>Loading career catalog...</p>
        ) : (
          <div style={{ display: 'grid', gap: '1rem' }}>
            {careers.map((c, idx) => (
              <div key={idx} style={{ padding: '1rem', background: '#f8fafc', borderRadius: 'var(--radius-md)', border: '1px solid var(--border)' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
                  <div>
                    <strong style={{ fontSize: '1.1rem', color: 'var(--text-primary)' }}>{c.title}</strong>
                    <span className="role-tag" style={{ marginLeft: '0.5rem', backgroundColor: '#f1f5f9', color: 'var(--text-secondary)' }}>{c.domain}</span>
                    <p style={{ fontSize: '0.875rem', color: 'var(--text-secondary)', marginTop: '0.35rem' }}>{c.description}</p>
                  </div>
                  <button onClick={() => handleDeleteCareer(c.title)} className="btn btn-danger btn-sm">
                    <Trash2 size={14} /> Delete
                  </button>
                </div>

                <div style={{ marginTop: '0.75rem', fontSize: '0.825rem', display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
                  <strong style={{ color: 'var(--text-secondary)' }}>Required:</strong>
                  {c.required_skills?.map((s, i) => (
                    <span key={i} style={{ background: '#eff6ff', color: 'var(--primary)', padding: '0.1rem 0.4rem', borderRadius: '4px', fontWeight: 600 }}>{s}</span>
                  ))}
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default AdminCareers;
