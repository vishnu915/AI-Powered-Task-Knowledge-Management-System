import React, { useEffect, useState } from 'react';
import { analyticsAPI } from '../services/api';
import './Analytics.css';

function Analytics() {
  const [analytics, setAnalytics] = useState(null);

  useEffect(() => {
    loadAnalytics();
  }, []);

  const loadAnalytics = async () => {
    try {
      const response = await analyticsAPI.getAnalytics();
      setAnalytics(response.data);
    } catch (error) {
      console.error('Error loading analytics:', error);
    }
  };

  if (!analytics) return <div className="container">Loading...</div>;

  return (
    <div className="container">
      <h1>Analytics</h1>

      <div className="analytics-section">
        <h2>Task Statistics</h2>
        <div className="stats-grid">
          <div className="stat-box">
            <div className="stat-label">Total Tasks</div>
            <div className="stat-number">{analytics.tasks.total}</div>
          </div>
          <div className="stat-box">
            <div className="stat-label">Completed</div>
            <div className="stat-number">{analytics.tasks.completed}</div>
          </div>
          <div className="stat-box">
            <div className="stat-label">Pending</div>
            <div className="stat-number">{analytics.tasks.pending}</div>
          </div>
          <div className="stat-box">
            <div className="stat-label">In Progress</div>
            <div className="stat-number">{analytics.tasks.in_progress}</div>
          </div>
          <div className="stat-box highlight">
            <div className="stat-label">Completion Rate</div>
            <div className="stat-number">{analytics.tasks.completion_rate}%</div>
          </div>
        </div>
      </div>

      {analytics.top_searches.length > 0 && (
        <div className="card">
          <h2>Top Search Queries</h2>
          <table className="analytics-table">
            <thead>
              <tr>
                <th>Query</th>
                <th>Count</th>
              </tr>
            </thead>
            <tbody>
              {analytics.top_searches.map((search, index) => (
                <tr key={index}>
                  <td>{search.query}</td>
                  <td>{search.count}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {analytics.recent_activity.length > 0 && (
        <div className="card">
          <h2>Recent Activity</h2>
          <div className="activity-list">
            {analytics.recent_activity.map((activity) => (
              <div key={activity.id} className="activity-item">
                <div className="activity-user">{activity.user}</div>
                <div className="activity-action">{activity.action}</div>
                <div className="activity-details">{activity.details}</div>
                <div className="activity-time">
                  {new Date(activity.timestamp).toLocaleString()}
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

export default Analytics;
