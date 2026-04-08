import React, { useEffect, useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { tasksAPI, analyticsAPI } from '../services/api';
import './Dashboard.css';

function Dashboard() {
  const { user } = useAuth();
  const [stats, setStats] = useState(null);
  const [recentTasks, setRecentTasks] = useState([]);

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      const [analyticsRes, tasksRes] = await Promise.all([
        analyticsAPI.getAnalytics(),
        tasksAPI.getTasks()
      ]);
      setStats(analyticsRes.data);
      setRecentTasks(tasksRes.data.slice(0, 5));
    } catch (error) {
      console.error('Error loading dashboard:', error);
    }
  };

  return (
    <div className="container">
      <h1>Dashboard</h1>
      <p>Welcome, {user?.full_name || user?.email}!</p>

      {stats && (
        <div className="dashboard-grid">
          <div className="stat-card">
            <h3>Total Tasks</h3>
            <div className="stat-value">{stats.tasks.total}</div>
          </div>
          <div className="stat-card">
            <h3>Completed</h3>
            <div className="stat-value">{stats.tasks.completed}</div>
          </div>
          <div className="stat-card">
            <h3>Pending</h3>
            <div className="stat-value">{stats.tasks.pending}</div>
          </div>
          <div className="stat-card">
            <h3>Completion Rate</h3>
            <div className="stat-value">{stats.tasks.completion_rate}%</div>
          </div>
        </div>
      )}

      <div className="card">
        <h2>Recent Tasks</h2>
        {recentTasks.length > 0 ? (
          <ul className="task-list">
            {recentTasks.map(task => (
              <li key={task.id}>
                <span className={`status-badge status-${task.status}`}>{task.status}</span>
                {task.title}
              </li>
            ))}
          </ul>
        ) : (
          <p>No tasks available</p>
        )}
      </div>
    </div>
  );
}

export default Dashboard;
