import React from 'react';
import ReactDOM from 'react-dom/client';
import CosmicBanner from './CosmicBanner';
import './index.css';

function App() {
  return (
    <div className="app">
      <div className="container">
        <h1>Prwire.co - 728x90 Cosmic Banner</h1>
        <p>Standard leaderboard banner with cosmic theme and real media outlet logos</p>
        
        <div className="banner-showcase">
          <CosmicBanner />
        </div>
        
        <div className="banner-info">
          <h3>Banner Specifications</h3>
          <ul>
            <li><strong>Dimensions:</strong> 728 × 90 pixels (Standard Leaderboard)</li>
            <li><strong>Technology:</strong> React + CSS3 Animations</li>
            <li><strong>Theme:</strong> Cosmic space design</li>
            <li><strong>Logos:</strong> Forbes, Yahoo, AP, HT, BBC, Insider</li>
            <li><strong>Responsive:</strong> Adapts to mobile devices</li>
            <li><strong>Animations:</strong> Floating particles, glowing effects</li>
          </ul>
        </div>
        
        <div className="usage-examples">
          <h3>Usage Examples</h3>
          <div className="examples-grid">
            <div className="example-card">
              <h4>Website Header</h4>
              <p>Perfect for top-of-page banner advertisements</p>
            </div>
            <div className="example-card">
              <h4>Blog Integration</h4>
              <p>Ideal for content marketing and blog monetization</p>
            </div>
            <div className="example-card">
              <h4>Email Campaigns</h4>
              <p>Eye-catching banner for email marketing</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(<App />);

export default App;
