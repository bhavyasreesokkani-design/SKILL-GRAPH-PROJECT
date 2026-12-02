import React from 'react';
import { Link, useNavigate, useLocation } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { Layers, LogOut, User, Shield, FileText, Compass, Award, BarChart2 } from 'lucide-react';

const Navbar = () => {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  const isActive = (path) => location.pathname === path;

  return (
    <nav className="navbar">
      <Link to="/" className="navbar-brand">
        <Layers size={22} style={{ color: '#2563eb' }} />
        <span>SkillGraph</span>
      </Link>

      <div className="nav-links">
        {user ? (
          <>
            {user.role === 'admin' ? (
              <>
                <Link to="/admin/dashboard" className={`nav-item ${isActive('/admin/dashboard') ? 'active' : ''}`}>
                  <BarChart2 size={16} /> Overview
                </Link>
                <Link to="/admin/users" className={`nav-item ${isActive('/admin/users') ? 'active' : ''}`}>
                  Users
                </Link>
                <Link to="/admin/skills" className={`nav-item ${isActive('/admin/skills') ? 'active' : ''}`}>
                  Skills
                </Link>
                <Link to="/admin/careers" className={`nav-item ${isActive('/admin/careers') ? 'active' : ''}`}>
                  Careers
                </Link>
                <Link to="/admin/roadmaps" className={`nav-item ${isActive('/admin/roadmaps') ? 'active' : ''}`}>
                  Roadmaps
                </Link>
              </>
            ) : (
              <>
                <Link to="/dashboard" className={`nav-item ${isActive('/dashboard') ? 'active' : ''}`}>
                  Dashboard
                </Link>
                <Link to="/resume" className={`nav-item ${isActive('/resume') ? 'active' : ''}`}>
                  <FileText size={16} /> Resume Upload
                </Link>
                <Link to="/skills" className={`nav-item ${isActive('/skills') ? 'active' : ''}`}>
                  <Award size={16} /> Skills
                </Link>
                <Link to="/recommendations" className={`nav-item ${isActive('/recommendations') ? 'active' : ''}`}>
                  <Compass size={16} /> Careers
                </Link>
                <Link to="/resume-builder" className={`nav-item ${isActive('/resume-builder') ? 'active' : ''}`}>
                  Resume Builder
                </Link>
              </>
            )}

            <div className="user-badge">
              {user.role === 'admin' ? <Shield size={14} style={{ color: '#7c3aed' }} /> : <User size={14} />}
              <span>{user.name}</span>
              <span className={`role-tag ${user.role}`}>{user.role}</span>
            </div>

            <button onClick={handleLogout} className="btn btn-outline btn-sm">
              <LogOut size={14} /> Logout
            </button>
          </>
        ) : (
          <>
            <Link to="/login" className={`nav-item ${isActive('/login') ? 'active' : ''}`}>
              Login
            </Link>
            <Link to="/register" className="btn btn-primary btn-sm">
              Get Started
            </Link>
          </>
        )}
      </div>
    </nav>
  );
};

export default Navbar;
