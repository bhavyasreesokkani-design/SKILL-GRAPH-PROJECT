import React, { useState, useEffect } from 'react';
import api from '../../services/api';
import { FileText, Download, Save, Plus, Trash2, CheckCircle2, AlertCircle, Eye, RefreshCw, X } from 'lucide-react';

const ResumeBuilder = () => {
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    phone: '',
    location: '',
    linkedin: '',
    github: '',
    portfolio: '',
    summary: '',
    education: [],
    experience: [],
    projects: [],
    technical_skills: [],
    soft_skills: [],
    certifications: [],
    achievements: []
  });

  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [downloading, setDownloading] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  const [techSkillInput, setTechSkillInput] = useState('');

  const fetchData = async () => {
    setLoading(true);
    try {
      const res = await api.get('/resume-builder/data');
      setFormData(res.data);
    } catch (err) {
      setError('Failed to load resume builder data.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData();
  }, []);

  const handleSave = async (e) => {
    if (e) e.preventDefault();
    setSaving(true);
    setError('');
    setSuccess('');
    try {
      const res = await api.post('/resume-builder/data', formData);
      setFormData(res.data);
      setSuccess('Resume data saved successfully!');
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to save resume data.');
    } finally {
      setSaving(false);
    }
  };

  const handleDownloadPDF = async () => {
    setDownloading(true);
    setError('');
    try {
      // First save latest data
      await api.post('/resume-builder/data', formData);
      
      // Trigger PDF download response
      const response = await api.get('/resume-builder/download-pdf', {
        responseType: 'blob'
      });
      
      const blob = new Blob([response.data], { type: 'application/pdf' });
      const url = window.URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.href = url;
      const cleanName = (formData.name || 'candidate').toLowerCase().replace(/\s+/g, '_');
      link.setAttribute('download', `${cleanName}_one_page_resume.pdf`);
      document.body.appendChild(link);
      link.click();
      link.remove();
      window.URL.revokeObjectURL(url);
      setSuccess('One-page PDF downloaded successfully!');
    } catch (err) {
      setError('Failed to generate PDF document.');
    } finally {
      setDownloading(false);
    }
  };

  // Helper Array Manipulations
  const handleAddEducation = () => {
    setFormData({
      ...formData,
      education: [...formData.education, { degree: '', college: '', year: '', cgpa: '' }]
    });
  };

  const handleRemoveEducation = (index) => {
    setFormData({
      ...formData,
      education: formData.education.filter((_, i) => i !== index)
    });
  };

  const handleAddExperience = () => {
    setFormData({
      ...formData,
      experience: [...formData.experience, { company: '', role: '', duration: '', description: '' }]
    });
  };

  const handleRemoveExperience = (index) => {
    setFormData({
      ...formData,
      experience: formData.experience.filter((_, i) => i !== index)
    });
  };

  const handleAddProject = () => {
    setFormData({
      ...formData,
      projects: [...formData.projects, { name: '', technologies: '', link: '', description: '' }]
    });
  };

  const handleRemoveProject = (index) => {
    setFormData({
      ...formData,
      projects: formData.projects.filter((_, i) => i !== index)
    });
  };

  const handleAddTechSkill = () => {
    if (!techSkillInput.trim()) return;
    if (!formData.technical_skills.includes(techSkillInput.trim())) {
      setFormData({
        ...formData,
        technical_skills: [...formData.technical_skills, techSkillInput.trim()]
      });
    }
    setTechSkillInput('');
  };

  const handleRemoveTechSkill = (skill) => {
    setFormData({
      ...formData,
      technical_skills: formData.technical_skills.filter(s => s !== skill)
    });
  };

  if (loading) {
    return <div className="main-content"><p style={{ textAlign: 'center', padding: '3rem', color: 'var(--text-muted)' }}>Loading One-Page Resume Builder...</p></div>;
  }

  return (
    <div className="main-content" style={{ maxWidth: '1400px' }}>
      {/* Header Bar */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '1rem', marginBottom: '1.5rem' }}>
        <div>
          <h1 style={{ fontSize: '1.75rem', fontWeight: 700, display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <FileText style={{ color: 'var(--primary)' }} /> One-Page Professional Resume Builder
          </h1>
          <p style={{ color: 'var(--text-secondary)' }}>
            Build and preview a clean, single-page resume optimized for HR ATS systems and viva demonstration.
          </p>
        </div>

        <div style={{ display: 'flex', gap: '0.75rem' }}>
          <button onClick={handleSave} className="btn btn-outline" disabled={saving}>
            <Save size={16} /> {saving ? 'Saving...' : 'Save Draft'}
          </button>
          <button onClick={handleDownloadPDF} className="btn btn-primary" disabled={downloading}>
            {downloading ? <RefreshCw size={16} className="spin" /> : <Download size={16} />}
            <span>Download One-Page PDF</span>
          </button>
        </div>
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

      {/* Split View Container */}
      <div style={{ display: 'grid', gridTemplateColumns: 'minmax(450px, 1.1fr) minmax(420px, 0.9fr)', gap: '1.5rem', alignItems: 'start' }}>
        
        {/* Left Column: Form Editor */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: '1.25rem' }}>
          
          {/* Section 1: Personal Details */}
          <div className="card" style={{ margin: 0 }}>
            <h3 style={{ fontSize: '1.1rem', fontWeight: 700, marginBottom: '0.85rem' }}>1. Personal Information</h3>
            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '0.75rem' }}>
              <div className="form-group">
                <label className="form-label">Full Name</label>
                <input type="text" className="form-input" value={formData.name} onChange={(e) => setFormData({...formData, name: e.target.value})} />
              </div>
              <div className="form-group">
                <label className="form-label">Email</label>
                <input type="email" className="form-input" value={formData.email} onChange={(e) => setFormData({...formData, email: e.target.value})} />
              </div>
              <div className="form-group">
                <label className="form-label">Phone</label>
                <input type="text" className="form-input" value={formData.phone} onChange={(e) => setFormData({...formData, phone: e.target.value})} />
              </div>
              <div className="form-group">
                <label className="form-label">Location</label>
                <input type="text" className="form-input" value={formData.location} onChange={(e) => setFormData({...formData, location: e.target.value})} />
              </div>
              <div className="form-group">
                <label className="form-label">LinkedIn</label>
                <input type="text" className="form-input" value={formData.linkedin} onChange={(e) => setFormData({...formData, linkedin: e.target.value})} />
              </div>
              <div className="form-group">
                <label className="form-label">GitHub</label>
                <input type="text" className="form-input" value={formData.github} onChange={(e) => setFormData({...formData, github: e.target.value})} />
              </div>
            </div>

            <div className="form-group" style={{ marginBottom: 0 }}>
              <label className="form-label">Professional Summary</label>
              <textarea className="form-textarea" rows="2" value={formData.summary} onChange={(e) => setFormData({...formData, summary: e.target.value})} />
            </div>
          </div>

          {/* Section 2: Technical Skills */}
          <div className="card" style={{ margin: 0 }}>
            <h3 style={{ fontSize: '1.1rem', fontWeight: 700, marginBottom: '0.85rem' }}>2. Technical Skills</h3>
            <div style={{ display: 'flex', gap: '0.5rem', marginBottom: '0.85rem' }}>
              <input
                type="text"
                className="form-input"
                placeholder="Add skill (e.g. PyTorch)..."
                value={techSkillInput}
                onChange={(e) => setTechSkillInput(e.target.value)}
              />
              <button type="button" onClick={handleAddTechSkill} className="btn btn-outline btn-sm">
                <Plus size={14} /> Add
              </button>
            </div>

            <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.35rem' }}>
              {formData.technical_skills.map((s, idx) => (
                <span key={idx} style={{ fontSize: '0.8rem', fontWeight: 600, padding: '0.2rem 0.5rem', borderRadius: '4px', background: '#eff6ff', color: 'var(--primary)', border: '1px solid #bfdbfe', display: 'inline-flex', alignItems: 'center', gap: '0.3rem' }}>
                  {s}
                  <button type="button" onClick={() => handleRemoveTechSkill(s)} style={{ background: 'none', border: 'none', cursor: 'pointer', color: 'var(--primary)', padding: 0 }}>
                    <X size={12} />
                  </button>
                </span>
              ))}
            </div>
          </div>

          {/* Section 3: Work Experience */}
          <div className="card" style={{ margin: 0 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.85rem' }}>
              <h3 style={{ fontSize: '1.1rem', fontWeight: 700 }}>3. Work Experience</h3>
              <button type="button" onClick={handleAddExperience} className="btn btn-outline btn-sm">
                <Plus size={14} /> Add Experience
              </button>
            </div>

            {formData.experience.map((exp, idx) => (
              <div key={idx} style={{ padding: '0.85rem', background: '#f8fafc', borderRadius: 'var(--radius-md)', border: '1px solid var(--border)', marginBottom: '0.75rem' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '0.5rem' }}>
                  <span style={{ fontWeight: 700, fontSize: '0.9rem' }}>Experience #{idx + 1}</span>
                  <button type="button" onClick={() => handleRemoveExperience(idx)} style={{ background: 'none', border: 'none', color: 'var(--danger)', cursor: 'pointer' }}>
                    <Trash2 size={14} />
                  </button>
                </div>
                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '0.5rem', marginBottom: '0.5rem' }}>
                  <input type="text" className="form-input" placeholder="Company" value={exp.company} onChange={(e) => {
                    const next = [...formData.experience]; next[idx].company = e.target.value; setFormData({...formData, experience: next});
                  }} />
                  <input type="text" className="form-input" placeholder="Role / Position" value={exp.role} onChange={(e) => {
                    const next = [...formData.experience]; next[idx].role = e.target.value; setFormData({...formData, experience: next});
                  }} />
                </div>
                <input type="text" className="form-input" placeholder="Duration (e.g. Jun 2024 - Present)" value={exp.duration} style={{ marginBottom: '0.5rem' }} onChange={(e) => {
                  const next = [...formData.experience]; next[idx].duration = e.target.value; setFormData({...formData, experience: next});
                }} />
                <textarea className="form-textarea" rows="2" placeholder="Key achievements & bullet points..." value={exp.description} onChange={(e) => {
                  const next = [...formData.experience]; next[idx].description = e.target.value; setFormData({...formData, experience: next});
                }} />
              </div>
            ))}
          </div>

          {/* Section 4: Key Projects */}
          <div className="card" style={{ margin: 0 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.85rem' }}>
              <h3 style={{ fontSize: '1.1rem', fontWeight: 700 }}>4. Key Projects</h3>
              <button type="button" onClick={handleAddProject} className="btn btn-outline btn-sm">
                <Plus size={14} /> Add Project
              </button>
            </div>

            {formData.projects.map((proj, idx) => (
              <div key={idx} style={{ padding: '0.85rem', background: '#f8fafc', borderRadius: 'var(--radius-md)', border: '1px solid var(--border)', marginBottom: '0.75rem' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '0.5rem' }}>
                  <span style={{ fontWeight: 700, fontSize: '0.9rem' }}>Project #{idx + 1}</span>
                  <button type="button" onClick={() => handleRemoveProject(idx)} style={{ background: 'none', border: 'none', color: 'var(--danger)', cursor: 'pointer' }}>
                    <Trash2 size={14} />
                  </button>
                </div>
                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '0.5rem', marginBottom: '0.5rem' }}>
                  <input type="text" className="form-input" placeholder="Project Name" value={proj.name} onChange={(e) => {
                    const next = [...formData.projects]; next[idx].name = e.target.value; setFormData({...formData, projects: next});
                  }} />
                  <input type="text" className="form-input" placeholder="Tech Stack" value={proj.technologies} onChange={(e) => {
                    const next = [...formData.projects]; next[idx].technologies = e.target.value; setFormData({...formData, projects: next});
                  }} />
                </div>
                <textarea className="form-textarea" rows="2" placeholder="Project description & key outcomes..." value={proj.description} onChange={(e) => {
                  const next = [...formData.projects]; next[idx].description = e.target.value; setFormData({...formData, projects: next});
                }} />
              </div>
            ))}
          </div>

          {/* Section 5: Education */}
          <div className="card" style={{ margin: 0 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.85rem' }}>
              <h3 style={{ fontSize: '1.1rem', fontWeight: 700 }}>5. Education</h3>
              <button type="button" onClick={handleAddEducation} className="btn btn-outline btn-sm">
                <Plus size={14} /> Add Education
              </button>
            </div>

            {formData.education.map((edu, idx) => (
              <div key={idx} style={{ padding: '0.85rem', background: '#f8fafc', borderRadius: 'var(--radius-md)', border: '1px solid var(--border)', marginBottom: '0.75rem' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '0.5rem' }}>
                  <span style={{ fontWeight: 700, fontSize: '0.9rem' }}>Education #{idx + 1}</span>
                  <button type="button" onClick={() => handleRemoveEducation(idx)} style={{ background: 'none', border: 'none', color: 'var(--danger)', cursor: 'pointer' }}>
                    <Trash2 size={14} />
                  </button>
                </div>
                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '0.5rem' }}>
                  <input type="text" className="form-input" placeholder="Degree (e.g. B.Tech)" value={edu.degree} onChange={(e) => {
                    const next = [...formData.education]; next[idx].degree = e.target.value; setFormData({...formData, education: next});
                  }} />
                  <input type="text" className="form-input" placeholder="College / University" value={edu.college} onChange={(e) => {
                    const next = [...formData.education]; next[idx].college = e.target.value; setFormData({...formData, education: next});
                  }} />
                  <input type="text" className="form-input" placeholder="Graduation Year" value={edu.year} onChange={(e) => {
                    const next = [...formData.education]; next[idx].year = e.target.value; setFormData({...formData, education: next});
                  }} />
                  <input type="text" className="form-input" placeholder="CGPA / Marks" value={edu.cgpa} onChange={(e) => {
                    const next = [...formData.education]; next[idx].cgpa = e.target.value; setFormData({...formData, education: next});
                  }} />
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Right Column: Real-Time Live One-Page Resume Preview Container */}
        <div style={{ position: 'sticky', top: '90px' }}>
          <div className="card" style={{ padding: '1.25rem', margin: 0, background: '#ffffff', boxShadow: 'var(--shadow-md)', border: '1px solid #cbd5e1' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem', borderBottom: '1px solid var(--border)', paddingBottom: '0.75rem' }}>
              <span style={{ fontSize: '0.875rem', fontWeight: 700, color: 'var(--text-secondary)', display: 'flex', alignItems: 'center', gap: '0.4rem' }}>
                <Eye size={16} style={{ color: 'var(--primary)' }} /> Live One-Page PDF Preview
              </span>
              <span className="role-tag" style={{ backgroundColor: '#1e40af' }}>1-Page Output Budget</span>
            </div>

            {/* Simulated 8.5x11 Sheet Container */}
            <div style={{
              background: '#ffffff',
              border: '1px solid #e2e8f0',
              padding: '1.5rem',
              borderRadius: '4px',
              minHeight: '620px',
              fontFamily: 'Helvetica, Arial, sans-serif',
              fontSize: '11px',
              color: '#0f172a',
              lineHeight: 1.35
            }}>
              {/* Candidate Header */}
              <div style={{ textAlign: 'center', marginBottom: '8px' }}>
                <h2 style={{ fontSize: '18px', fontWeight: 800, color: '#0f172a', margin: 0 }}>{formData.name || 'YOUR NAME'}</h2>
                <div style={{ fontSize: '9px', color: '#475569', marginTop: '3px' }}>
                  {[formData.email, formData.phone, formData.location, formData.linkedin ? `LinkedIn: ${formData.linkedin}` : null, formData.github ? `GitHub: ${formData.github}` : null].filter(Boolean).join(' | ')}
                </div>
              </div>
              <hr style={{ border: 0, borderTop: '1px solid #cbd5e1', marginBottom: '8px' }} />

              {/* Summary */}
              {formData.summary && (
                <div style={{ marginBottom: '8px' }}>
                  <div style={{ fontSize: '10px', fontWeight: 800, color: '#1e40af', textTransform: 'uppercase', marginBottom: '2px' }}>Professional Summary</div>
                  <div style={{ fontSize: '9.5px', color: '#1e293b' }}>{formData.summary}</div>
                </div>
              )}

              {/* Skills */}
              {(formData.technical_skills.length > 0 || formData.soft_skills.length > 0) && (
                <div style={{ marginBottom: '8px' }}>
                  <div style={{ fontSize: '10px', fontWeight: 800, color: '#1e40af', textTransform: 'uppercase', marginBottom: '2px' }}>Skills & Competencies</div>
                  {formData.technical_skills.length > 0 && (
                    <div style={{ fontSize: '9.5px' }}><strong>Technical Skills:</strong> {formData.technical_skills.join(', ')}</div>
                  )}
                  {formData.soft_skills.length > 0 && (
                    <div style={{ fontSize: '9.5px' }}><strong>Soft Skills:</strong> {formData.soft_skills.join(', ')}</div>
                  )}
                </div>
              )}

              {/* Work Experience */}
              {formData.experience.length > 0 && (
                <div style={{ marginBottom: '8px' }}>
                  <div style={{ fontSize: '10px', fontWeight: 800, color: '#1e40af', textTransform: 'uppercase', marginBottom: '3px' }}>Work Experience</div>
                  {formData.experience.map((exp, i) => (
                    <div key={i} style={{ marginBottom: '5px' }}>
                      <div style={{ display: 'flex', justifyContent: 'space-between', fontWeight: 700, fontSize: '9.5px' }}>
                        <span>{exp.role} — <i>{exp.company}</i></span>
                        <span style={{ fontSize: '9px', color: '#64748b' }}>{exp.duration}</span>
                      </div>
                      <div style={{ fontSize: '9px', color: '#334155' }}>{exp.description}</div>
                    </div>
                  ))}
                </div>
              )}

              {/* Projects */}
              {formData.projects.length > 0 && (
                <div style={{ marginBottom: '8px' }}>
                  <div style={{ fontSize: '10px', fontWeight: 800, color: '#1e40af', textTransform: 'uppercase', marginBottom: '3px' }}>Key Projects</div>
                  {formData.projects.map((proj, i) => (
                    <div key={i} style={{ marginBottom: '5px' }}>
                      <div style={{ fontWeight: 700, fontSize: '9.5px' }}>
                        {proj.name} {proj.technologies ? <span style={{ fontWeight: 400, color: '#64748b' }}>({proj.technologies})</span> : null}
                      </div>
                      <div style={{ fontSize: '9px', color: '#334155' }}>{proj.description}</div>
                    </div>
                  ))}
                </div>
              )}

              {/* Education */}
              {formData.education.length > 0 && (
                <div style={{ marginBottom: '8px' }}>
                  <div style={{ fontSize: '10px', fontWeight: 800, color: '#1e40af', textTransform: 'uppercase', marginBottom: '3px' }}>Education</div>
                  {formData.education.map((edu, i) => (
                    <div key={i} style={{ display: 'flex', justifyContent: 'space-between', fontSize: '9.5px', marginBottom: '3px' }}>
                      <span><strong>{edu.degree}</strong> — {edu.college}</span>
                      <span style={{ fontSize: '9px', color: '#64748b' }}>Year: {edu.year} {edu.cgpa ? `| CGPA: ${edu.cgpa}` : ''}</span>
                    </div>
                  ))}
                </div>
              )}

              {/* Certifications */}
              {formData.certifications.length > 0 && (
                <div>
                  <div style={{ fontSize: '10px', fontWeight: 800, color: '#1e40af', textTransform: 'uppercase', marginBottom: '2px' }}>Certifications</div>
                  <div style={{ fontSize: '9px' }}>
                    {formData.certifications.map(c => `${c.name}${c.issuer ? ` (${c.issuer})` : ''}`).join(', ')}
                  </div>
                </div>
              )}
            </div>

            {/* Bottom Download Action */}
            <button
              onClick={handleDownloadPDF}
              className="btn btn-primary"
              disabled={downloading}
              style={{ width: '100%', marginTop: '1rem' }}
            >
              {downloading ? <RefreshCw size={16} className="spin" /> : <Download size={16} />}
              <span>Download PDF Resume</span>
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ResumeBuilder;
