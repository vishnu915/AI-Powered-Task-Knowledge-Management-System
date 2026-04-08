import React, { useEffect, useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { tasksAPI } from '../services/api';
import './Tasks.css';

function Tasks() {
  const { isAdmin } = useAuth();
  const [tasks, setTasks] = useState([]);
  const [users, setUsers] = useState([]);
  const [filter, setFilter] = useState('');
  const [showForm, setShowForm] = useState(false);
  const [formData, setFormData] = useState({ title: '', description: '', assigned_to: '' });
  const [error, setError] = useState('');

  useEffect(() => {
    loadTasks();
    if (isAdmin()) {
      loadUsers();
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [filter]);

  const loadTasks = async () => {
    try {
      const params = filter ? { status: filter } : {};
      const response = await tasksAPI.getTasks(params);
      setTasks(response.data);
    } catch (error) {
      console.error('Error loading tasks:', error);
    }
  };

  const loadUsers = async () => {
    try {
      // We'll use a simple approach: hardcode known users or fetch from a users endpoint
      // For now, set the known users
      setUsers([
        { id: 1, name: 'Admin User', email: 'admin@example.com' },
        { id: 2, name: 'Regular User', email: 'user@example.com' }
      ]);
    } catch (error) {
      console.error('Error loading users:', error);
    }
  };

  const handleCreate = async (e) => {
    e.preventDefault();
    setError('');
    
    try {
      // Convert assigned_to to integer
      const taskData = {
        ...formData,
        assigned_to: parseInt(formData.assigned_to, 10)
      };
      
      // Validate
      if (!taskData.assigned_to || isNaN(taskData.assigned_to)) {
        setError('Please select a user to assign the task to');
        return;
      }
      
      await tasksAPI.createTask(taskData);
      setShowForm(false);
      setFormData({ title: '', description: '', assigned_to: '' });
      setError('');
      loadTasks();
    } catch (error) {
      console.error('Error creating task:', error);
      setError(error.response?.data?.detail || 'Error creating task. Please check the user ID.');
    }
  };

  const handleStatusChange = async (taskId, newStatus) => {
    try {
      await tasksAPI.updateTask(taskId, { status: newStatus });
      loadTasks();
    } catch (error) {
      alert('Error updating task');
    }
  };

  return (
    <div className="container">
      <div className="tasks-header">
        <h1>Tasks</h1>
        {isAdmin() && (
          <button onClick={() => setShowForm(!showForm)} className="btn btn-primary">
            {showForm ? 'Cancel' : 'Create Task'}
          </button>
        )}
      </div>

      <div className="filter-bar">
        <select value={filter} onChange={(e) => setFilter(e.target.value)}>
          <option value="">All Tasks</option>
          <option value="pending">Pending</option>
          <option value="in_progress">In Progress</option>
          <option value="completed">Completed</option>
        </select>
      </div>

      {showForm && isAdmin() && (
        <div className="card">
          <h3>Create New Task</h3>
          {error && <div className="error-message" style={{color: 'red', marginBottom: '10px'}}>{error}</div>}
          <form onSubmit={handleCreate}>
            <div className="form-group">
              <label>Title</label>
              <input
                type="text"
                value={formData.title}
                onChange={(e) => setFormData({...formData, title: e.target.value})}
                required
              />
            </div>
            <div className="form-group">
              <label>Description</label>
              <textarea
                value={formData.description}
                onChange={(e) => setFormData({...formData, description: e.target.value})}
              />
            </div>
            <div className="form-group">
              <label>Assign To</label>
              <select
                value={formData.assigned_to}
                onChange={(e) => setFormData({...formData, assigned_to: e.target.value})}
                required
              >
                <option value="">Select a user...</option>
                {users.map(u => (
                  <option key={u.id} value={u.id}>
                    {u.name} ({u.email})
                  </option>
                ))}
              </select>
            </div>
            <button type="submit" className="btn btn-success">Create</button>
          </form>
        </div>
      )}

      <div className="tasks-grid">
        {tasks.map(task => (
          <div key={task.id} className="task-card">
            <div className="task-header">
              <h3>{task.title}</h3>
              <span className={`status-badge status-${task.status}`}>{task.status}</span>
            </div>
            <p>{task.description}</p>
            <div className="task-meta">
              <small>Assigned to: {task.assigned_user_name}</small>
              <small>Created by: {task.creator_name}</small>
            </div>
            <div className="task-actions">
              <select
                value={task.status}
                onChange={(e) => handleStatusChange(task.id, e.target.value)}
              >
                <option value="pending">Pending</option>
                <option value="in_progress">In Progress</option>
                <option value="completed">Completed</option>
              </select>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

export default Tasks;
