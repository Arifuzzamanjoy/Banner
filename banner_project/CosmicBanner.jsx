import React, { useEffect, useState } from 'react';
import './CosmicBanner.css';

const CosmicBanner = () => {
  const [particles, setParticles] = useState([]);

  useEffect(() => {
    // Generate cosmic particles
    const newParticles = [];
    for (let i = 0; i < 30; i++) {
      newParticles.push({
        id: i,
        left: Math.random() * 100,
        animationDelay: Math.random() * 6,
        size: Math.random() * 3 + 1,
      });
    }
    setParticles(newParticles);
  }, []);

  const logos = [
    { name: 'Forbes', bgColor: '#1e3a8a', textColor: '#ffffff' },
    { name: 'yahoo!', bgColor: '#7c3aed', textColor: '#ffffff' },
    { name: 'AP', bgColor: '#ffffff', textColor: '#000000' },
    { name: 'HT', bgColor: '#06b6d4', textColor: '#ffffff' },
    { name: 'BBC', bgColor: '#000000', textColor: '#ffffff' },
    { name: 'INSIDER', bgColor: '#0ea5e9', textColor: '#ffffff' },
  ];

  return (
    <div className="cosmic-banner">
      {/* Cosmic Background */}
      <div className="cosmic-background">
        {particles.map((particle) => (
          <div
            key={particle.id}
            className="cosmic-particle"
            style={{
              left: `${particle.left}%`,
              animationDelay: `${particle.animationDelay}s`,
              width: `${particle.size}px`,
              height: `${particle.size}px`,
            }}
          />
        ))}
      </div>

      {/* Main Content Container */}
      <div className="banner-content">
        {/* Left Section - Business Info */}
        <div className="business-section">
          <div className="business-title">Prwire.co</div>
          <div className="business-price">Only $10</div>
          <div className="business-description">
            Editorial Links<br />
            from Popular<br />
            Sites
          </div>
        </div>

        {/* Center Section - Premium Media Outlets */}
        <div className="media-section">
          <div className="media-header">Premium Media Outlets</div>
          <div className="logos-container">
            {logos.map((logo, index) => (
              <div
                key={logo.name}
                className="logo-item"
                style={{
                  backgroundColor: logo.bgColor,
                  color: logo.textColor,
                  animationDelay: `${index * 0.2}s`,
                }}
              >
                {logo.name}
              </div>
            ))}
          </div>
        </div>

        {/* Right Section - Stats */}
        <div className="stats-section">
          <div className="stat-item">
            <div className="stat-label">DR 92</div>
            <div className="stat-icon">⚡</div>
          </div>
          <div className="stat-item">
            <div className="stat-value">327M</div>
            <div className="stat-label">Traffic<br />Upto</div>
          </div>
          <div className="stat-item">
            <div className="stat-icon">↑</div>
            <div className="stat-label">Rank<br />Boost</div>
          </div>
        </div>
      </div>

      {/* Cosmic Overlay Effects */}
      <div className="cosmic-overlay"></div>
    </div>
  );
};

export default CosmicBanner;
