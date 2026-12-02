import React, { useState, useEffect } from 'react';
import { useLocation } from 'react-router-dom';
import api from '../../services/api';
import { 
  MapPin, CheckCircle, Clock, Circle, ArrowRight, BookOpen, AlertCircle, 
  RefreshCw, Youtube, PlayCircle, FileText, CheckCircle2, XCircle, 
  HelpCircle, ExternalLink, Award, X 
} from 'lucide-react';

const STATUS_THEME = {
  "Completed": { bg: "#f0fdf4", text: "#16a34a", border: "#bbf7d0", icon: CheckCircle },
  "In Progress": { bg: "#eff6ff", text: "#2563eb", border: "#bfdbfe", icon: Clock },
  "Not Started": { bg: "#f8fafc", text: "#64748b", border: "#e2e8f0", icon: Circle }
};

const CareerRoadmap = () => {
  const location = useLocation();
  const initialCareer = location.state?.careerTitle || "Backend Developer";

  const [selectedCareer, setSelectedCareer] = useState(initialCareer);
  const [availableCareers, setAvailableCareers] = useState([]);
  const [roadmapData, setRoadmapData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [updatingTopic, setUpdatingTopic] = useState('');
  const [error, setError] = useState('');

  // Active section toggles per topic (e.g. 'videos' or 'quiz' or null)
  const [activeTabPerTopic, setActiveTabPerTopic] = useState({});

  // Mock Test Modal State
  const [activeQuizTopic, setActiveQuizTopic] = useState(null); // item object
  const [userAnswers, setUserAnswers] = useState({});
  const [quizResult, setQuizResult] = useState(null);
  const [submittingQuiz, setSubmittingQuiz] = useState(false);

  // Load list of available careers
  useEffect(() => {
    const fetchCareers = async () => {
      try {
        const res = await api.get('/careers');
        setAvailableCareers(res.data);
      } catch (err) {
        console.error("Failed to fetch careers list:", err);
      }
    };
    fetchCareers();
  }, []);

  // Fetch roadmap for selected career
  const fetchRoadmap = async (careerTitle) => {
    setLoading(true);
    setError('');
    try {
      const res = await api.get(`/roadmap/${encodeURIComponent(careerTitle)}`);
      setRoadmapData(res.data);
    } catch (err) {
      setError(err.response?.data?.detail || `Failed to load roadmap for '${careerTitle}'.`);
      setRoadmapData(null);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (selectedCareer) {
      fetchRoadmap(selectedCareer);
    }
  }, [selectedCareer]);

  const handleStatusToggle = async (topicName, currentStatus) => {
    // Cycle status: Not Started -> In Progress -> Completed -> Not Started
    const nextStatus = 
      currentStatus === "Not Started" ? "In Progress" :
      currentStatus === "In Progress" ? "Completed" : "Not Started";

    setUpdatingTopic(topicName);
    try {
      const res = await api.put('/progress/update-topic', {
        career_title: selectedCareer,
        topic_name: topicName,
        status: nextStatus
      });
      setRoadmapData(res.data);
    } catch (err) {
      setError("Failed to update learning progress.");
    } finally {
      setUpdatingTopic('');
    }
  };

  const toggleTopicSection = (topicName, section) => {
    setActiveTabPerTopic(prev => ({
      ...prev,
      [topicName]: prev[topicName] === section ? null : section
    }));
  };

  // Mock Test Handlers
  const handleOpenMockTest = (topicItem) => {
    setActiveQuizTopic(topicItem);
    setUserAnswers({});
    setQuizResult(null);
  };

  const handleSelectOption = (questionId, optionIndex) => {
    if (quizResult) return; // locked after submission
    setUserAnswers(prev => ({
      ...prev,
      [questionId]: optionIndex
    }));
  };

  const handleSubmitQuiz = async () => {
    if (!activeQuizTopic || !activeQuizTopic.mock_test) return;
    const questions = activeQuizTopic.mock_test.questions;
    
    // Calculate Score
    let correctCount = 0;
    questions.forEach(q => {
      if (userAnswers[q.id] === q.correct_index) {
        correctCount += 1;
      }
    });

    const scorePct = (correctCount / questions.length) * 100;
    setSubmittingQuiz(true);

    try {
      const res = await api.post('/progress/submit-mock-test', {
        career_title: selectedCareer,
        topic_name: activeQuizTopic.topic,
        score: scorePct,
        answers: userAnswers
      });
      setQuizResult(res.data);
      // Refresh roadmap to update progress bar if passed
      fetchRoadmap(selectedCareer);
    } catch (err) {
      setError("Failed to submit mock test.");
    } finally {
      setSubmittingQuiz(false);
    }
  };

  return (
    <div className="main-content">
      {/* Header & Career Selector */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '1rem', marginBottom: '2rem' }}>
        <div>
          <h1 style={{ fontSize: '1.75rem', fontWeight: 700, display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <MapPin style={{ color: 'var(--primary)' }} /> Career Learning Roadmap
          </h1>
          <p style={{ color: 'var(--text-secondary)' }}>
            Step-by-step roadmap with YouTube video tutorials, links, and interactive mock tests.
          </p>
        </div>

        {/* Career Selector Dropdown */}
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          <label style={{ fontSize: '0.9rem', fontWeight: 600, color: 'var(--text-secondary)' }}>Target Role:</label>
          <select
            className="form-select"
            value={selectedCareer}
            onChange={(e) => setSelectedCareer(e.target.value)}
            style={{ minWidth: '220px', fontWeight: 600 }}
          >
            {availableCareers.map(c => (
              <option key={c.title} value={c.title}>{c.title}</option>
            ))}
          </select>
        </div>
      </div>

      {error && (
        <div className="alert alert-danger" style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          <AlertCircle size={16} />
          <span>{error}</span>
        </div>
      )}

      {loading ? (
        <p style={{ textAlign: 'center', padding: '3rem', color: 'var(--text-muted)' }}>Loading learning roadmap...</p>
      ) : roadmapData ? (
        <div>
          {/* Progress Overview Card */}
          <div className="card" style={{ marginBottom: '2rem', background: '#ffffff', padding: '1.75rem' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '1rem', marginBottom: '1rem' }}>
              <div>
                <h2 style={{ fontSize: '1.35rem', fontWeight: 700 }}>{roadmapData.career_title} Roadmap</h2>
                <span className="role-tag" style={{ backgroundColor: '#eff6ff', color: 'var(--primary)', border: '1px solid #bfdbfe', marginTop: '0.35rem' }}>
                  {roadmapData.domain}
                </span>
              </div>

              <div style={{ textAlign: 'right' }}>
                <div style={{ fontSize: '1.75rem', fontWeight: 800, color: 'var(--primary)', lineHeight: 1 }}>
                  {roadmapData.overall_percentage}%
                </div>
                <div style={{ fontSize: '0.8rem', fontWeight: 600, color: 'var(--text-secondary)', marginTop: '0.2rem' }}>
                  {roadmapData.completed_count} of {roadmapData.total_count} Topics Completed
                </div>
              </div>
            </div>

            {/* Overall Progress Bar */}
            <div style={{ width: '100%', height: '10px', backgroundColor: '#e2e8f0', borderRadius: '5px', overflow: 'hidden', marginBottom: '1rem' }}>
              <div style={{
                width: `${roadmapData.overall_percentage}%`,
                height: '100%',
                backgroundColor: 'var(--primary)',
                transition: 'width 0.3s ease'
              }} />
            </div>

            <div style={{ fontSize: '0.875rem', color: 'var(--text-secondary)', display: 'flex', alignItems: 'center', gap: '0.4rem' }}>
              <BookOpen size={16} style={{ color: 'var(--primary)' }} />
              <strong>Current Focus Topic:</strong> <span>{roadmapData.current_topic}</span>
            </div>
          </div>

          {/* Step-by-Step Level Topics */}
          <div style={{ display: 'grid', gap: '1.5rem' }}>
            {roadmapData.topics.map((item, index) => {
              const theme = STATUS_THEME[item.status] || STATUS_THEME["Not Started"];
              const StatusIcon = theme.icon;
              const isUpdating = updatingTopic === item.topic;
              const activeTab = activeTabPerTopic[item.topic];
              const videos = item.youtube_videos || [];
              const mockTest = item.mock_test;

              return (
                <div
                  key={index}
                  className="card"
                  style={{
                    padding: '1.5rem',
                    margin: 0,
                    borderLeft: `4px solid ${theme.text}`
                  }}
                >
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', flexWrap: 'wrap', gap: '1rem' }}>
                    <div style={{ flex: 1, minWidth: '280px' }}>
                      <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '0.35rem' }}>
                        <span style={{ fontSize: '0.75rem', fontWeight: 800, padding: '0.15rem 0.5rem', borderRadius: '4px', backgroundColor: '#f1f5f9', color: 'var(--text-secondary)' }}>
                          LEVEL {item.level}
                        </span>
                        <h3 style={{ fontSize: '1.15rem', fontWeight: 700 }}>{item.topic}</h3>
                      </div>

                      {/* Required & Known Skills Tags */}
                      <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.4rem', marginTop: '0.75rem', marginBottom: '1rem' }}>
                        {item.skills.map((s, idx) => {
                          const isKnown = item.known_skills.includes(s);
                          return (
                            <span
                              key={idx}
                              style={{
                                fontSize: '0.775rem',
                                fontWeight: 600,
                                padding: '0.2rem 0.55rem',
                                borderRadius: '4px',
                                backgroundColor: isKnown ? '#f0fdf4' : '#f8fafc',
                                color: isKnown ? '#15803d' : '#64748b',
                                border: isKnown ? '1px solid #86efac' : '1px solid #cbd5e1'
                              }}
                            >
                              {isKnown ? `✓ ${s}` : `○ ${s}`}
                            </span>
                          );
                        })}
                      </div>

                      {/* Feature Action Buttons: YouTube Videos & Mock Test */}
                      <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem' }}>
                        <button
                          type="button"
                          onClick={() => toggleTopicSection(item.topic, 'videos')}
                          className="btn btn-sm"
                          style={{
                            backgroundColor: activeTab === 'videos' ? '#dc2626' : '#fef2f2',
                            color: activeTab === 'videos' ? '#ffffff' : '#dc2626',
                            border: '1px solid #fca5a5',
                            fontWeight: 600,
                            display: 'inline-flex',
                            alignItems: 'center',
                            gap: '0.35rem'
                          }}
                        >
                          <Youtube size={15} />
                          <span>YouTube Tutorials ({videos.length})</span>
                        </button>

                        <button
                          type="button"
                          onClick={() => handleOpenMockTest(item)}
                          className="btn btn-sm"
                          style={{
                            backgroundColor: '#f0fdf4',
                            color: '#16a34a',
                            border: '1px solid #86efac',
                            fontWeight: 600,
                            display: 'inline-flex',
                            alignItems: 'center',
                            gap: '0.35rem'
                          }}
                        >
                          <FileText size={15} />
                          <span>Take Mock Test</span>
                        </button>
                      </div>
                    </div>

                    {/* Status Toggle Control */}
                    <button
                      onClick={() => handleStatusToggle(item.topic, item.status)}
                      disabled={isUpdating}
                      style={{
                        display: 'inline-flex',
                        alignItems: 'center',
                        gap: '0.4rem',
                        padding: '0.4rem 0.85rem',
                        borderRadius: 'var(--radius-md)',
                        backgroundColor: theme.bg,
                        color: theme.text,
                        border: `1px solid ${theme.border}`,
                        fontWeight: 700,
                        fontSize: '0.85rem',
                        cursor: 'pointer',
                        transition: 'all 0.15s ease'
                      }}
                      title="Click to cycle status: Not Started -> In Progress -> Completed"
                    >
                      {isUpdating ? <RefreshCw size={14} className="spin" /> : <StatusIcon size={14} />}
                      <span>{item.status}</span>
                    </button>
                  </div>

                  {/* Collapsible YouTube Video Suggestions Panel */}
                  {activeTab === 'videos' && (
                    <div style={{ marginTop: '1.25rem', paddingTop: '1.25rem', borderTop: '1px solid var(--border)' }}>
                      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.85rem' }}>
                        <h4 style={{ fontSize: '0.95rem', fontWeight: 700, color: '#dc2626', display: 'flex', alignItems: 'center', gap: '0.35rem' }}>
                          <Youtube size={16} /> Recommended YouTube Video Tutorials
                        </h4>
                        <a
                          href={`https://www.youtube.com/results?search_query=${encodeURIComponent(item.topic)}+tutorial`}
                          target="_blank"
                          rel="noreferrer"
                          style={{ fontSize: '0.8rem', fontWeight: 600, color: 'var(--primary)', display: 'inline-flex', alignItems: 'center', gap: '0.2rem' }}
                        >
                          Search More Videos <ExternalLink size={12} />
                        </a>
                      </div>

                      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(260px, 1fr))', gap: '0.85rem' }}>
                        {videos.map((vid, vIdx) => (
                          <div
                            key={vIdx}
                            style={{
                              padding: '0.85rem',
                              background: '#fafafa',
                              borderRadius: 'var(--radius-md)',
                              border: '1px solid #e5e7eb',
                              display: 'flex',
                              flexDirection: 'column',
                              justify: 'space-between'
                            }}
                          >
                            <div>
                              <div style={{ fontSize: '0.875rem', fontWeight: 700, color: 'var(--text-primary)', marginBottom: '0.35rem', lineHeight: 1.35 }}>
                                {vid.title}
                              </div>
                              <div style={{ fontSize: '0.75rem', color: 'var(--text-secondary)', marginBottom: '0.75rem' }}>
                                <strong>{vid.channel}</strong> • <span>{vid.duration}</span>
                              </div>
                            </div>

                            <a
                              href={vid.url}
                              target="_blank"
                              rel="noreferrer"
                              className="btn btn-sm"
                              style={{
                                width: '100%',
                                backgroundColor: '#dc2626',
                                color: '#ffffff',
                                border: 'none',
                                justifyContent: 'center',
                                fontWeight: 600,
                                gap: '0.35rem'
                              }}
                            >
                              <PlayCircle size={14} /> Watch Tutorial ↗
                            </a>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              );
            })}
          </div>
        </div>
      ) : null}

      {/* Interactive Mock Test Modal Overlay */}
      {activeQuizTopic && (
        <div style={{
          position: 'fixed',
          top: 0,
          left: 0,
          right: 0,
          bottom: 0,
          backgroundColor: 'rgba(15, 23, 42, 0.65)',
          display: 'flex',
          justifyContent: 'center',
          alignItems: 'center',
          zIndex: 1000,
          padding: '1rem',
          backdropFilter: 'blur(4px)'
        }}>
          <div style={{
            background: '#ffffff',
            borderRadius: 'var(--radius-lg)',
            maxWidth: '680px',
            width: '100%',
            maxHeight: '90vh',
            overflowY: 'auto',
            padding: '1.75rem',
            boxShadow: 'var(--shadow-lg)'
          }}>
            {/* Modal Header */}
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.25rem', borderBottom: '1px solid var(--border)', pb: '0.75rem' }}>
              <div>
                <span style={{ fontSize: '0.75rem', fontWeight: 800, color: 'var(--primary)', textTransform: 'uppercase', letterSpacing: '0.5px' }}>
                  Interactive Assessment
                </span>
                <h3 style={{ fontSize: '1.3rem', fontWeight: 700, margin: 0 }}>
                  {activeQuizTopic.topic} Mock Test
                </h3>
              </div>
              <button
                type="button"
                onClick={() => setActiveQuizTopic(null)}
                style={{ background: 'none', border: 'none', cursor: 'pointer', color: 'var(--text-muted)' }}
              >
                <X size={20} />
              </button>
            </div>

            {/* Quiz Results Banner */}
            {quizResult && (
              <div
                className={`alert ${quizResult.passed ? 'alert-success' : 'alert-danger'}`}
                style={{ marginBottom: '1.5rem', padding: '1rem' }}
              >
                <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', fontWeight: 800, fontSize: '1.1rem', marginBottom: '0.25rem' }}>
                  {quizResult.passed ? <CheckCircle2 size={20} /> : <XCircle size={20} />}
                  <span>{quizResult.passed ? 'Test Passed!' : 'Assessment Incomplete'}</span>
                </div>
                <p style={{ margin: 0, fontSize: '0.9rem' }}>{quizResult.message}</p>
              </div>
            )}

            {/* Questions List */}
            {activeQuizTopic.mock_test && activeQuizTopic.mock_test.questions ? (
              <div style={{ display: 'grid', gap: '1.5rem' }}>
                {activeQuizTopic.mock_test.questions.map((q, idx) => {
                  const selectedOpt = userAnswers[q.id];
                  const isCorrect = selectedOpt === q.correct_index;

                  return (
                    <div
                      key={q.id}
                      style={{
                        padding: '1rem',
                        background: '#f8fafc',
                        borderRadius: 'var(--radius-md)',
                        border: '1px solid #e2e8f0'
                      }}
                    >
                      <div style={{ fontWeight: 700, fontSize: '0.95rem', marginBottom: '0.75rem', color: 'var(--text-primary)' }}>
                        Q{idx + 1}: {q.question}
                      </div>

                      <div style={{ display: 'grid', gap: '0.5rem' }}>
                        {q.options.map((opt, oIdx) => {
                          let optBg = '#ffffff';
                          let optBorder = '#cbd5e1';
                          let optColor = 'var(--text-primary)';

                          if (selectedOpt === oIdx) {
                            optBg = '#eff6ff';
                            optBorder = '#3b82f6';
                            optColor = '#1d4ed8';
                          }

                          if (quizResult) {
                            if (oIdx === q.correct_index) {
                              optBg = '#f0fdf4';
                              optBorder = '#22c55e';
                              optColor = '#15803d';
                            } else if (selectedOpt === oIdx && !isCorrect) {
                              optBg = '#fef2f2';
                              optBorder = '#ef4444';
                              optColor = '#b91c1c';
                            }
                          }

                          return (
                            <label
                              key={oIdx}
                              style={{
                                display: 'flex',
                                alignItems: 'center',
                                gap: '0.6rem',
                                padding: '0.6rem 0.85rem',
                                borderRadius: 'var(--radius-md)',
                                background: optBg,
                                border: `1.5px solid ${optBorder}`,
                                color: optColor,
                                fontSize: '0.875rem',
                                fontWeight: selectedOpt === oIdx ? 700 : 500,
                                cursor: quizResult ? 'default' : 'pointer',
                                transition: 'all 0.15s ease'
                              }}
                            >
                              <input
                                type="radio"
                                name={`q_${q.id}`}
                                disabled={!!quizResult}
                                checked={selectedOpt === oIdx}
                                onChange={() => handleSelectOption(q.id, oIdx)}
                              />
                              <span>{opt}</span>
                            </label>
                          );
                        })}
                      </div>

                      {/* Show Explanation After Submission */}
                      {quizResult && (
                        <div style={{ marginTop: '0.75rem', paddingTop: '0.75rem', borderTop: '1px dashed #cbd5e1', fontSize: '0.825rem', color: '#475569' }}>
                          <strong>Explanation:</strong> {q.explanation}
                        </div>
                      )}
                    </div>
                  );
                })}
              </div>
            ) : (
              <p style={{ color: 'var(--text-muted)' }}>No mock test questions available for this topic.</p>
            )}

            {/* Modal Actions */}
            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '0.75rem', marginTop: '1.5rem', paddingTop: '1rem', borderTop: '1px solid var(--border)' }}>
              <button
                type="button"
                onClick={() => setActiveQuizTopic(null)}
                className="btn btn-outline"
              >
                {quizResult ? 'Close' : 'Cancel'}
              </button>

              {!quizResult && (
                <button
                  type="button"
                  onClick={handleSubmitQuiz}
                  disabled={submittingQuiz || Object.keys(userAnswers).length === 0}
                  className="btn btn-primary"
                >
                  {submittingQuiz ? <RefreshCw size={16} className="spin" /> : <Award size={16} />}
                  <span>Submit Mock Test</span>
                </button>
              )}
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default CareerRoadmap;
