import React from 'react';
import { Link } from 'react-router-dom';
import { Layers, ArrowRight, CheckCircle, Shield, FileText, Compass, Award } from 'lucide-react';

const LandingPage = () => {
  return (
    <div className="main-content">
      {/* Hero Section */}
      <div style={{ textAlign: 'center', padding: '3rem 1rem', maxWidth: '800px', margin: '0 auto' }}>
        <div style={{ 
          display: 'inline-flex', 
          alignItems: 'center', 
          gap: '0.5rem', 
          padding: '0.35rem 0.85rem', 
          borderRadius: '9999px', 
          backgroundColor: '#eff6ff', 
          color: 'var(--primary)', 
          fontSize: '0.875rem', 
          fontWeight: 600,
          marginBottom: '1.5rem' 
        }}>
          <Layers size={16} /> Knowledge Graph Powered Career Intelligence
        </div>

        <h1 style={{ fontSize: '2.5rem', fontWeight: 800, lineHeight: 1.25, color: 'var(--text-primary)', marginBottom: '1rem' }}>
          Discover Your Ideal Career Path with SkillGraph
        </h1>

        <p style={{ fontSize: '1.1rem', color: 'var(--text-secondary)', marginBottom: '2rem' }}>
          SkillGraph analyzes your resume, extracts your skills dynamically using NLP, connects with a Neo4j Knowledge Graph, identifies skill gaps, and generates step-by-step career roadmaps.
        </p>

        <div style={{ display: 'flex', justifyContent: 'center', gap: '1rem' }}>
          <Link to="/register" className="btn btn-primary" style={{ padding: '0.75rem 1.75rem', fontSize: '1rem' }}>
            Get Started <ArrowRight size={18} />
          </Link>
          <Link to="/login" className="btn btn-outline" style={{ padding: '0.75rem 1.75rem', fontSize: '1rem' }}>
            Sign In
          </Link>
        </div>
      </div>

      {/* Core Features */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))', gap: '1.5rem', marginTop: '3rem' }}>
        <div className="card">
          <div style={{ padding: '0.75rem', borderRadius: 'var(--radius-md)', backgroundColor: '#eff6ff', color: 'var(--primary)', width: 'fit-content', marginBottom: '1rem' }}>
            <FileText size={24} />
          </div>
          <h3 style={{ fontSize: '1.15rem', fontWeight: 700, marginBottom: '0.5rem' }}>Dynamic Skill Parsing</h3>
          <p style={{ color: 'var(--text-secondary)', fontSize: '0.9rem' }}>
            Upload PDFs, scanned documents, or Word files. Our hybrid NLP pipeline extracts skills beyond fixed dictionary limits.
          </p>
        </div>

        <div className="card">
          <div style={{ padding: '0.75rem', borderRadius: 'var(--radius-md)', backgroundColor: '#f3e8ff', color: '#7c3aed', width: 'fit-content', marginBottom: '1rem' }}>
            <Compass size={24} />
          </div>
          <h3 style={{ fontSize: '1.15rem', fontWeight: 700, marginBottom: '0.5rem' }}>Knowledge Graph Matching</h3>
          <p style={{ color: 'var(--text-secondary)', fontSize: '0.9rem' }}>
            Career recommendations powered by graph traversal in Neo4j, calculating transparent, explainable match scores.
          </p>
        </div>

        <div className="card">
          <div style={{ padding: '0.75rem', borderRadius: 'var(--radius-md)', backgroundColor: '#f0fdf4', color: 'var(--success)', width: 'fit-content', marginBottom: '1rem' }}>
            <Award size={24} />
          </div>
          <h3 style={{ fontSize: '1.15rem', fontWeight: 700, marginBottom: '0.5rem' }}>Roadmap & One-Page Resume</h3>
          <p style={{ color: 'var(--text-secondary)', fontSize: '0.9rem' }}>
            Track learning progress across target career skill gaps and generate a single-page professional resume PDF.
          </p>
        </div>
      </div>
    </div>
  );
};

export default LandingPage;
