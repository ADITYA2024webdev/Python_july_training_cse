import React, { useEffect, useState } from 'react';
import axios from 'axios';
import { motion } from 'framer-motion';

const App = () => {
  const [accessToken, setAccessToken] = useState('');
  const [playlists, setPlaylists] = useState([]);

  useEffect(() => {
    // Get access token from URL
    const params = new URLSearchParams(window.location.search);
    const token = params.get('access_token');
    if (token) {
      setAccessToken(token);
      fetchPlaylists(token);
    }
  }, []);

  const fetchPlaylists = async (token) => {
    try {
      const response = await axios.get('https://api.spotify.com/v1/me/playlists', {
        headers: {
          Authorization: 'Bearer ' + token,
        },
      });
      setPlaylists(response.data.items);
    } catch (error) {
      console.error('Error fetching playlists', error);
    }
  };

  const containerVariants = {
    hidden: { opacity: 0 },
    visible: {
      opacity: 1,
      transition: {
        staggerChildren: 0.2,
      },
    },
  };

  const itemVariants = {
    hidden: { opacity: 0, y: 20 },
    visible: { opacity: 1, y: 0 },
  };

  return (
    <div style={{ padding: '20px', fontFamily: 'Arial, sans-serif' }}>
      <h1>Spotify Playlists</h1>
      {!accessToken ? (
        <a href="http://localhost:8888/login" style={{ fontSize: '20px', color: '#1DB954' }}>
          Login with Spotify
        </a>
      ) : (
        <motion.div
          variants={containerVariants}
          initial="hidden"
          animate="visible"
          style={{ display: 'flex', flexWrap: 'wrap', gap: '20px' }}
        >
          {playlists.map((playlist) => (
            <motion.div
              key={playlist.id}
              variants={itemVariants}
              style={{
                background: '#282828',
                color: 'white',
                borderRadius: '10px',
                padding: '10px',
                width: '200px',
                cursor: 'pointer',
                boxShadow: '0 4px 8px rgba(0,0,0,0.3)',
                display: 'flex',
                flexDirection: 'column',
                alignItems: 'center',
              }}
              whileHover={{ scale: 1.05, boxShadow: '0 8px 16px rgba(0,0,0,0.5)' }}
            >
              <img
                src={playlist.images[0]?.url}
                alt={playlist.name}
                style={{ width: '100%', borderRadius: '10px' }}
              />
              <h3 style={{ marginTop: '10px', textAlign: 'center' }}>{playlist.name}</h3>
              <p>{playlist.tracks.total} tracks</p>
            </motion.div>
          ))}
        </motion.div>
      )}
    </div>
  );
};

export default App;
