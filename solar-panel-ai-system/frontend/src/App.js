import React, { useState, useEffect } from 'react';
import './App.css';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

function App() {
  const [systemStatus, setSystemStatus] = useState(null);
  const [loading, setLoading] = useState(false);

  const fetchStatus = async () => {
    try {
      setLoading(true);
      const response = await fetch({API_URL}/status);
      const data = await response.json();
      setSystemStatus(data);
    } catch (error) {
      console.error('Error fetching status:', error);
    } finally {
      setLoading(false);
    }
  };

  const runAnalysis = async () => {
    try {
      setLoading(true);
      const response = await fetch({API_URL}/analyze, { method: 'POST' });
      const data = await response.json();
      console.log('Analysis result:', data);
      alert('Analysis completed! Check console for details.');
    } catch (error) {
      console.error('Error running analysis:', error);
      alert('Analysis failed. Check console for details.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchStatus();
  }, []);

  return (
    <div className="App">
      <header className="App-header">
        <h1>🌞 Solar Panel AI System</h1>
        <p>Advanced AI-powered solar panel cleaning optimization</p>
        
        <div className="controls">
          <button onClick={fetchStatus} disabled={loading}>
            {loading ? 'Loading...' : 'Refresh Status'}
          </button>
          
          <button onClick={runAnalysis} disabled={loading}>
            {loading ? 'Running...' : 'Run Analysis'}
          </button>
        </div>

        {systemStatus && (
          <div className="status">
            <h3>System Status</h3>
            <pre>{JSON.stringify(systemStatus, null, 2)}</pre>
          </div>
        )}
      </header>
    </div>
  );
}

export default App;
