import React, { useState } from 'react';
import { searchAPI } from '../services/api';
import './Search.css';

function Search() {
  const [query, setQuery] = useState('');
  const [results, setResults] = useState([]);
  const [searching, setSearching] = useState(false);

  const handleSearch = async (e) => {
    e.preventDefault();
    if (!query.trim()) return;

    setSearching(true);
    try {
      const response = await searchAPI.search(query);
      setResults(response.data);
    } catch (error) {
      alert('Error performing search');
    } finally {
      setSearching(false);
    }
  };

  return (
    <div className="container">
      <h1>AI-Powered Search</h1>
      
      <div className="card">
        <form onSubmit={handleSearch} className="search-form">
          <input
            type="text"
            placeholder="Search documents using natural language..."
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            className="search-input"
          />
          <button type="submit" className="btn btn-primary" disabled={searching}>
            {searching ? 'Searching...' : 'Search'}
          </button>
        </form>
      </div>

      {results.length > 0 && (
        <div className="search-results">
          <h2>Results ({results.length})</h2>
          {results.map((result, index) => (
            <div key={index} className="result-card">
              <div className="result-header">
                <h3>{result.filename}</h3>
                <span className="score-badge">Score: {result.score.toFixed(3)}</span>
              </div>
              <p className="result-content">{result.content}</p>
            </div>
          ))}
        </div>
      )}

      {results.length === 0 && query && !searching && (
        <div className="card">
          <p>No results found. Try a different query.</p>
        </div>
      )}
    </div>
  );
}

export default Search;
