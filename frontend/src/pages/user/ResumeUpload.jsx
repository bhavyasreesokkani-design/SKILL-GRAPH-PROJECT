import React, { useState, useEffect } from 'react';
import api from '../../services/api';
import { UploadCloud, FileText, CheckCircle, AlertCircle, Trash2, Eye, RefreshCw, Award } from 'lucide-react';

const ResumeUpload = () => {
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [loadingResume, setLoadingResume] = useState(true);
  const [resumeData, setResumeData] = useState(null);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  const fetchResume = async () => {
    setLoadingResume(true);
    try {
      const res = await api.get('/resume/my-resume');
      setResumeData(res.data);
    } catch (err) {
      if (err.response?.status !== 404) {
        setError('Failed to fetch resume status.');
      } else {
        setResumeData(null);
      }
    } finally {
      setLoadingResume(false);
    }
  };

  useEffect(() => {
    fetchResume();
  }, []);

  const handleFileChange = (e) => {
    const selected = e.target.files[0];
    setError('');
    setSuccess('');
    if (selected) {
      const ext = selected.name.split('.').pop().toLowerCase();
      if (!['pdf', 'docx', 'doc'].includes(ext)) {
        setError('Invalid file format. Only PDF, DOCX, and DOC files are supported.');
        setFile(null);
        return;
      }
      if (selected.size > 10 * 1024 * 1024) {
        setError('File size exceeds maximum allowed limit of 10MB.');
        setFile(null);
        return;
      }
      setFile(selected);
    }
  };

  const handleUpload = async (e) => {
    e.preventDefault();
    if (!file) {
      setError('Please select a file to upload.');
      return;
    }

    const formData = new FormData();
    formData.append('file', file);

    setUploading(true);
    setError('');
    setSuccess('');

    try {
      const res = await api.post('/resume/upload', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });
      setSuccess(`Resume '${res.data.original_filename}' uploaded and processed successfully!`);
      setResumeData(res.data);
      setFile(null);
    } catch (err) {
      setError(err.response?.data?.detail || 'Resume upload or processing failed. Please try again.');
    } finally {
      setUploading(false);
    }
  };

  const handleDelete = async () => {
    if (!window.confirm('Are you sure you want to remove your uploaded resume?')) return;
    try {
      await api.delete('/resume/my-resume');
      setSuccess('Resume removed successfully.');
      setResumeData(null);
    } catch (err) {
      setError('Failed to delete resume.');
    }
  };

  return (
    <div className="main-content">
      <div style={{ marginBottom: '2rem' }}>
        <h1 style={{ fontSize: '1.75rem', fontWeight: 700, display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          <FileText style={{ color: 'var(--primary)' }} /> Resume Upload & Document Processing
        </h1>
        <p style={{ color: 'var(--text-secondary)' }}>
          Upload your resume (PDF or DOCX). Our system extracts text, performs OCR for scanned documents if needed, and dynamic skill detection.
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

      {/* Existing Resume Status */}
      {resumeData ? (
        <div className="card" style={{ marginBottom: '2rem', borderLeft: '4px solid var(--success)' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', flexWrap: 'wrap', gap: '1rem' }}>
            <div>
              <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '0.5rem' }}>
                <CheckCircle style={{ color: 'var(--success)' }} size={20} />
                <h3 style={{ fontSize: '1.2rem', fontWeight: 700 }}>Resume Uploaded & Processed</h3>
                <span className="role-tag" style={{ backgroundColor: 'var(--success)' }}>Active</span>
                {resumeData.ocr_used && (
                  <span className="role-tag" style={{ backgroundColor: '#d97706' }}>OCR Triggered</span>
                )}
              </div>

              <div style={{ fontSize: '0.9rem', color: 'var(--text-secondary)', display: 'grid', gridTemplateColumns: 'auto 1fr', gap: '0.5rem 1.5rem', marginTop: '1rem' }}>
                <strong>Filename:</strong> <span>{resumeData.original_filename}</span>
                <strong>File Size:</strong> <span>{(resumeData.file_size / 1024).toFixed(1)} KB</span>
                <strong>Upload Date:</strong> <span>{new Date(resumeData.upload_date).toLocaleString()}</span>
                <strong>Processing Status:</strong> <span style={{ textTransform: 'capitalize', color: 'var(--success)', fontWeight: 600 }}>{resumeData.processing_status}</span>
              </div>
            </div>

            <div style={{ display: 'flex', gap: '0.5rem' }}>
              <button onClick={handleDelete} className="btn btn-danger btn-sm">
                <Trash2 size={14} /> Delete Resume
              </button>
            </div>
          </div>

          {/* Extracted Details Preview */}
          <div style={{ marginTop: '1.5rem', paddingTop: '1.5rem', borderTop: '1px solid var(--border)' }}>
            <h4 style={{ fontSize: '1rem', fontWeight: 700, marginBottom: '0.75rem', display: 'flex', alignItems: 'center', gap: '0.4rem' }}>
              <Eye size={16} /> Candidate Parsed Information
            </h4>
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '1rem', background: '#f8fafc', padding: '1rem', borderRadius: 'var(--radius-md)', fontSize: '0.875rem' }}>
              <div><strong>Extracted Name:</strong> {resumeData.parsed_info?.name || 'Not detected'}</div>
              <div><strong>Extracted Email:</strong> {resumeData.parsed_info?.email || 'Not detected'}</div>
              <div><strong>Extracted Phone:</strong> {resumeData.parsed_info?.phone || 'Not detected'}</div>
              <div>
                <strong>Links:</strong>{' '}
                {Object.values(resumeData.parsed_info?.links || {}).some(Boolean)
                  ? Object.entries(resumeData.parsed_info.links).map(([k, v]) => v ? `${k}: ${v} ` : null)
                  : 'None detected'}
              </div>
            </div>

            <div style={{ marginTop: '1rem' }}>
              <strong>Extracted Text Preview:</strong>
              <div style={{ background: '#0f172a', color: '#e2e8f0', padding: '0.85rem', borderRadius: 'var(--radius-md)', fontFamily: 'monospace', fontSize: '0.8rem', marginTop: '0.35rem', whiteSpace: 'pre-wrap', maxHeight: '150px', overflowY: 'auto' }}>
                {resumeData.extracted_text_preview}
              </div>
            </div>
          </div>
        </div>
      ) : null}

      {/* Upload Form */}
      <div className="card">
        <h3 style={{ fontSize: '1.2rem', fontWeight: 700, marginBottom: '1rem' }}>
          {resumeData ? 'Replace Current Resume' : 'Upload New Resume'}
        </h3>

        <form onSubmit={handleUpload}>
          <div 
            style={{ 
              border: '2px dashed var(--border)', 
              borderRadius: 'var(--radius-lg)', 
              padding: '2.5rem 1.5rem', 
              textAlign: 'center', 
              backgroundColor: file ? '#eff6ff' : '#f8fafc',
              cursor: 'pointer',
              marginBottom: '1.5rem',
              transition: 'all 0.15s ease'
            }}
            onClick={() => document.getElementById('file-input').click()}
          >
            <UploadCloud size={40} style={{ color: file ? 'var(--primary)' : 'var(--text-muted)', marginBottom: '0.75rem' }} />
            {file ? (
              <div>
                <p style={{ fontWeight: 600, color: 'var(--primary)' }}>{file.name}</p>
                <p style={{ fontSize: '0.825rem', color: 'var(--text-secondary)' }}>{(file.size / 1024).toFixed(1)} KB — Click to change file</p>
              </div>
            ) : (
              <div>
                <p style={{ fontWeight: 600, color: 'var(--text-primary)' }}>Click to select or drop your resume here</p>
                <p style={{ fontSize: '0.825rem', color: 'var(--text-muted)', marginTop: '0.25rem' }}>
                  Supports PDF, DOCX, DOC files up to 10MB
                </p>
              </div>
            )}
            <input
              id="file-input"
              type="file"
              accept=".pdf,.docx,.doc"
              onChange={handleFileChange}
              style={{ display: 'none' }}
            />
          </div>

          <button
            type="submit"
            className="btn btn-primary"
            disabled={uploading || !file}
            style={{ width: '100%' }}
          >
            {uploading ? (
              <>
                <RefreshCw size={18} className="spin" /> Processing & Extracting Text...
              </>
            ) : (
              <>
                <UploadCloud size={18} /> Upload & Process Resume
              </>
            )}
          </button>
        </form>
      </div>
    </div>
  );
};

export default ResumeUpload;
