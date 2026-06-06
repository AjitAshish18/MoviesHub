const express = require('express');
const cors = require('cors');

const app = express();
const PORT = process.env.PORT || 5000;

// Middleware
app.use(cors());
app.use(express.json());

// Dummy Movies Data (Migrated from frontend)
const dummyMovies = [
  { id: 1, title: 'Inception', genre: 'thriller', language: 'english', color: '#870000' },
  { id: 2, title: 'The Godfather', genre: 'crime', language: 'english', color: '#141e30' },
  { id: 3, title: 'Amélie', genre: 'romance', language: 'french', color: '#ff416c' },
  { id: 4, title: 'Shutter Island', genre: 'mystery', language: 'english', color: '#2b5876' },
  { id: 5, title: 'La Haine', genre: 'crime', language: 'french', color: '#1e212d' },
  { id: 6, title: 'Dilwale', genre: 'romance', language: 'hindi', color: '#ff7b54' },
  { id: 7, title: 'Drishyam', genre: 'mystery', language: 'hindi', color: '#3a4f41' },
  { id: 8, title: 'El Secreto de Sus Ojos', genre: 'mystery', language: 'spanish', color: '#4a3b32' },
  { id: 9, title: 'Contratiempo', genre: 'thriller', language: 'spanish', color: '#592e35' },
  { id: 10, title: 'Mad Max', genre: 'action', language: 'english', color: '#a34000' },
];

// API Endpoint to get movies with optional filtering
app.get('/api/movies', (req, res) => {
  const { genre, language } = req.query;
  
  let filteredMovies = dummyMovies;

  if (genre && genre !== 'all') {
    filteredMovies = filteredMovies.filter(movie => movie.genre === genre);
  }

  if (language && language !== 'all') {
    filteredMovies = filteredMovies.filter(movie => movie.language === language);
  }

  res.json(filteredMovies);
});

// Start the server
app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});
