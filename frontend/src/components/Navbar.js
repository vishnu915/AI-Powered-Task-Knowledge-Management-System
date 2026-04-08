import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import './Navbar.css';

function Navbar() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  return (
    <nav className="navbar">
      <div className="navbar-container">
        <Link to="/" className="navbar-brand">Task & Knowledge System</Link>
        <div className="navbar-menu">
          <Link to="/" className="navbar-link">Dashboard</Link>
          <Link to="/tasks" className="navbar-link">Tasks</Link>
          <Link to="/documents" className="navbar-link">Documents</Link>
          <Link to="/search" className="navbar-link">Search</Link>
          <Link to="/analytics" className="navbar-link">Analytics</Link>
        </div>
        <div className="navbar-user">
          <span className="user-name">{user?.full_name || user?.email}</span>
          <span className="user-role">({user?.role_name})</span>
          <button onClick={handleLogout} className="btn btn-logout">Logout</button>
        </div>
      </div>
    </nav>
  );
}

export default Navbar;
