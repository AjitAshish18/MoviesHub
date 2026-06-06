import React, { useState, useEffect } from 'react';
import './App.css';

function App() {
  const [genre, setGenre] = useState('all');
  const [language, setLanguage] = useState('all');
  const [industry, setIndustry] = useState('all');
  const [searchQuery, setSearchQuery] = useState('');
  const [movies, setMovies] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchMovies = async () => {
      setLoading(true);
      setError(null);
      try {
        const response = await fetch('http://localhost:5000/api/recommend', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json'
          },
          body: JSON.stringify({ genre, language, industry })
        });
        if (!response.ok) {
          throw new Error('Failed to fetch movies');
        }
        const data = await response.json();
        setMovies(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchMovies();
  }, [genre, language, industry]);

  const handleGenreChange = (e) => setGenre(e.target.value);
  const handleLanguageChange = (e) => setLanguage(e.target.value);
  const handleIndustryChange = (e) => setIndustry(e.target.value);
  
  const handleSearchKeyDown = (e) => {
    if (e.key === 'Enter' && searchQuery.trim() !== '') {
      window.open(`https://www.google.com/search?q=${encodeURIComponent(searchQuery.trim() + ' movie')}`, '_blank');
    }
  };

  return (
    <div className="app-container">
      {/* Navbar Section */}
      <nav className="navbar">
        <div className="nav-brand">MoviesHub</div>
        
        <div className="nav-search-container">
          <input 
            type="text" 
            className="search-input" 
            placeholder="Search and press Enter to Google..." 
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            onKeyDown={handleSearchKeyDown}
          />
        </div>
        
        <div className="nav-spacer"></div>
      </nav>

      {/* Main Content */}
      <main className="main-content">
        
        {/* User Preferences Section */}
        <section className="preferences-section">
          <div className="pref-group">
            <label className="pref-label" htmlFor="genre-select">Preferred Genre</label>
            <select 
              id="genre-select" 
              className="styled-select" 
              value={genre} 
              onChange={handleGenreChange}
            >
              <option value="all">All Genres</option>
              <option value="thriller">Thriller</option>
              <option value="mystery">Mystery</option>
              <option value="romance">Romance</option>
              <option value="action">Action</option>
              <option value="crime">Crime</option>
              <option value="adventure">Adventure</option>
              <option value="fantasy">Fantasy</option>
            </select>
          </div>

          <div className="pref-group">
            <label className="pref-label" htmlFor="language-select">Preferred Language</label>
            <select 
              id="language-select" 
              className="styled-select" 
              value={language} 
              onChange={handleLanguageChange}
            >
              <option value="all">All Languages</option>
              <option value="english">English</option>
              <option value="hindi">Hindi</option>
              <option value="spanish">Spanish</option>
              <option value="french">French</option>
              <option value="tamil">Tamil</option>
              <option value="telugu">Telugu</option>
              <option value="odia">Odia</option>
              <option value="bengali">Bengali</option>
              <option value="kannada">Kannada</option>
              <option value="malayalam">Malayalam</option>
              <option value="korean">Korean</option>
              <option value="japanese">Japanese</option>
              <option value="portuguese">Portuguese</option>
              <option value="cantonese">Cantonese</option>
            </select>
          </div>

          <div className="pref-group">
            <label className="pref-label" htmlFor="industry-select">Industry / Franchise</label>
            <select 
              id="industry-select" 
              className="styled-select" 
              value={industry} 
              onChange={handleIndustryChange}
            >
              <option value="all">All Industries</option>
              <option value="hollywood">Hollywood</option>
              <option value="bollywood">Bollywood (Hindi)</option>
              <option value="tollywood">Tollywood (Tamil/Telugu)</option>
              <option value="ollywood">Ollywood (Odia)</option>
              <option value="sandalwood">Sandalwood (Kannada)</option>
              <option value="marvel">Marvel Franchise</option>
              <option value="other">Other Global</option>
            </select>
          </div>
        </section>

        {/* Dynamic Posters Grid */}
        <section className="posters-section">
          <h2 className="section-title">Recommended Movies</h2>
          
          {loading && <div className="loading-state">Loading movies...</div>}
          {error && <div className="error-state">Error: {error}</div>}
          
          {!loading && !error && movies.length > 0 ? (
            <div className="posters-grid">
              {movies.map(movie => (
                <a 
                  key={movie.id} 
                  href={`https://www.google.com/search?q=${encodeURIComponent(movie.title + ' movie')}`} 
                  target="_blank" 
                  rel="noopener noreferrer"
                  style={{ textDecoration: 'none' }}
                >
                  <div 
                    className="poster-card" 
                    style={{ 
                      backgroundColor: movie.color,
                      backgroundImage: movie.image ? `url(${movie.image})` : 'none',
                      backgroundSize: 'cover',
                      backgroundPosition: 'center'
                    }}
                  >
                    <div className="poster-content">
                      <span className="poster-title" style={{fontSize: '24px', marginBottom: '10px', textAlign: 'center'}}>{movie.title}</span>
                      <span className="poster-meta" style={{textAlign: 'center'}}>{movie.genre.toUpperCase()} • {movie.language.toUpperCase()}</span>
                    </div>
                  </div>
                </a>
              ))}
            </div>
          ) : (
            !loading && !error && (
              <div className="no-movies-fallback">
                <p>No movies found for these preferences. Try changing your filters!</p>
              </div>
            )
          )}
        </section>

      </main>
    </div>
  );
}

export default App;
