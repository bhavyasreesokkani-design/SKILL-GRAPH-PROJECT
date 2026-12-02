import React, { useState, useEffect } from 'react';
import api from '../../services/api';
import { Award, Plus, Trash2, RefreshCw, CheckCircle, AlertCircle, Sparkles, Filter } from 'lucide-react';

const CATEGORY_COLORS = {
  "Technical": { bg: "#eff6ff", text: "#2563eb", border: "#bfdbfe" },
  "Framework": { bg: "#f3e8ff", text: "#7c3aed", border: "#e9d5ff" },
  "Library": { bg: "#f0fdf4", text: "#16a34a", border: "#bbf7d0" },
  "Tool": { bg: "#fffbeb", text: "#d97706", border: "#fef08a" },
  "Cloud": { bg: "#ecfeff", text: "#0891b2", border: "#a5f3fc" },
  "AI/ML": { bg: "#fdf2f8", text: "#db2777", border: "#fbcfe8" },
  "Soft Skill": { bg: "#f8fafc", text: "#475569", border: "#cbd5e1" },
  "Domain": { bg: "#f1f5f9", text: "#334155", border: "#cbd5e1" }
};

const SkillsView = () => {
  const [skillsData, setSkillsData] = useState({ total_skills: 0, skills: [] });
  const [loading, setLoading] = useState(true);
  const [extracting, setExtracting] = useState(false);
  const [newSkillName, setNewSkillName] = useState('');
  const [newSkillCategory, setNewSkillCategory] = useState('Technical');
  const [filterCategory, setFilterCategory] = useState('All');
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  const fetchSkills = async () => {
    setLoading(true);
    try {
      const res = await api.get('/skills/my-skills');
      setSkillsData(res.data);
    } catch (err) {
      setError('Failed to fetch user skills.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchSkills();
  }, []);

  const handleExtract = async () => {
    setExtracting(true);
    setError('');
    setSuccess('');
    try {
      const res = await api.post('/skills/extract-my-skills');
      setSkillsData(res.data);
      setSuccess(`Dynamically extracted ${res.data.total_skills} skills from your uploaded resume!`);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to extract skills. Make sure a valid resume is uploaded.');
    } finally {
      setExtracting(false);
    }
  };

  const handleAddSkill = async (e) => {
    e.preventDefault();
    if (!newSkillName.trim()) return;

    setError('');
    setSuccess('');
    try {
      const res = await api.post('/skills/my-skills', {
        skill_name: newSkillName.trim(),
        category: newSkillCategory
      });
      setSkillsData(res.data);
      setNewSkillName('');
      setSuccess(`Skill '${newSkillName.trim()}' added successfully.`);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to add skill.');
    }
  };

  const handleDeleteSkill = async (skillName) => {
    setError('');
    setSuccess('');
    try {
      const res = await api.delete(`/skills/my-skills/${encodeURIComponent(skillName)}`);
      setSkillsData(res.data);
      setSuccess(`Skill '${skillName}' removed.`);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to remove skill.');
    }
  };

  const filteredSkills = filterCategory === 'All' 
    ? skillsData.skills 
    : skillsData.skills.filter(s => s.category === filterCategory);

  const categories = ['All', ...new Set(skillsData.skills.map(s => s.category))];

  return (
    <div className="main-content">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '1rem', marginBottom: '2rem' }}>
        <div>
          <h1 style={{ fontSize: '1.75rem', fontWeight: 700, display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <Award style={{ color: 'var(--primary)' }} /> Detected Skills Profile
          </h1>
          <p style={{ color: 'var(--text-secondary)' }}>
            Dynamic skill extraction from your resume. Extracted skills are normalized and categorized.
          </p>
        </div>

        <button
          onClick={handleExtract}
          className="btn btn-primary"
          disabled={extracting}
        >
          {extracting ? (
            <>
              <RefreshCw size={18} className="spin" /> Extracting Skills...
            </>
          ) : (
            <>
              <Sparkles size={18} /> Extract Skills From Resume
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
          <CheckCircle size={16} />
          <span>{success}</span>
        </div>
      )}

      {/* Manual Skill Input & Filter Bar */}
      <div className="card" style={{ marginBottom: '1.5rem' }}>
        <div style={{ display: 'grid', gridTemplateColumns: '1fr auto', gap: '1.5rem', alignItems: 'center' }}>
          <form onSubmit={handleAddSkill} style={{ display: 'flex', gap: '0.75rem', flexWrap: 'wrap', alignItems: 'center' }}>
            <input
              type="text"
              className="form-input"
              style={{ maxWidth: '240px' }}
              placeholder="Add skill (e.g. PyTorch)..."
              value={newSkillName}
              onChange={(e) => setNewSkillName(e.target.value)}
            />
            <select
              className="form-select"
              style={{ maxWidth: '160px' }}
              value={newSkillCategory}
              onChange={(e) => setNewSkillCategory(e.target.value)}
            >
              <option value="Technical">Technical</option>
              <option value="Framework">Framework</option>
              <option value="Library">Library</option>
              <option value="Tool">Tool</option>
              <option value="Cloud">Cloud</option>
              <option value="AI/ML">AI/ML</option>
              <option value="Soft Skill">Soft Skill</option>
            </select>
            <button type="submit" className="btn btn-outline">
              <Plus size={16} /> Add Skill
            </button>
          </form>

          {/* Category Filter */}
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <Filter size={16} style={{ color: 'var(--text-muted)' }} />
            <select
              className="form-select"
              value={filterCategory}
              onChange={(e) => setFilterCategory(e.target.value)}
              style={{ minWidth: '130px' }}
            >
              {categories.map(c => (
                <option key={c} value={c}>{c} ({c === 'All' ? skillsData.skills.length : skillsData.skills.filter(s => s.category === c).length})</option>
              ))}
            </select>
          </div>
        </div>
      </div>

      {/* Skills Grid */}
      {loading ? (
        <p style={{ textAlign: 'center', padding: '2rem', color: 'var(--text-muted)' }}>Loading skills profile...</p>
      ) : filteredSkills.length === 0 ? (
        <div className="card" style={{ textAlign: 'center', padding: '3rem 1.5rem' }}>
          <Award size={48} style={{ color: 'var(--text-muted)', marginBottom: '1rem' }} />
          <h3 style={{ fontSize: '1.2rem', fontWeight: 700 }}>No skills detected yet</h3>
          <p style={{ color: 'var(--text-secondary)', fontSize: '0.9rem', marginTop: '0.5rem', marginBottom: '1.5rem' }}>
            Upload your resume and click 'Extract Skills From Resume' or add your skills manually above.
          </p>
        </div>
      ) : (
        <div>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
            <span style={{ fontSize: '0.9rem', color: 'var(--text-secondary)', fontWeight: 600 }}>
              Showing {filteredSkills.length} of {skillsData.total_skills} Total Skills
            </span>
          </div>

          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(220px, 1fr))', gap: '1rem' }}>
            {filteredSkills.map((item, idx) => {
              const styleTheme = CATEGORY_COLORS[item.category] || CATEGORY_COLORS["Technical"];
              return (
                <div
                  key={idx}
                  className="card"
                  style={{
                    padding: '1rem',
                    margin: 0,
                    border: `1px solid ${styleTheme.border}`,
                    display: 'flex',
                    flexDirection: 'column',
                    justify: 'space-between'
                  }}
                >
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
                    <h4 style={{ fontSize: '1.05rem', fontWeight: 700, color: 'var(--text-primary)' }}>
                      {item.normalized_skill}
                    </h4>
                    <button
                      onClick={() => handleDeleteSkill(item.normalized_skill)}
                      style={{ background: 'none', border: 'none', cursor: 'pointer', color: 'var(--text-muted)' }}
                      title="Remove Skill"
                    >
                      <Trash2 size={15} />
                    </button>
                  </div>

                  <div style={{ marginTop: '0.85rem', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                    <span style={{
                      fontSize: '0.725rem',
                      fontWeight: 700,
                      padding: '0.2rem 0.5rem',
                      borderRadius: 'var(--radius-sm)',
                      backgroundColor: styleTheme.bg,
                      color: styleTheme.text
                    }}>
                      {item.category}
                    </span>

                    <span style={{ fontSize: '0.75rem', color: 'var(--text-muted)', fontWeight: 600 }}>
                      {(item.confidence * 100).toFixed(0)}% confidence
                    </span>
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
};

export default SkillsView;
