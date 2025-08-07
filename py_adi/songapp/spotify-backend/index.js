require('dotenv').config();
const express = require('express');
const axios = require('axios');
const cors = require('cors');
const querystring = require('querystring');

const app = express();
const port = process.env.PORT || 8888;

app.use(cors());
app.use(express.json());

const client_id = process.env.SPOTIFY_CLIENT_ID; // Your Spotify client id
const client_secret = process.env.SPOTIFY_CLIENT_SECRET; // Your Spotify client secret
const redirect_uri = process.env.REDIRECT_URI || 'http://localhost:8888/callback';

app.get('/login', (req, res) => {
  const scope = 'user-read-private user-read-email playlist-read-private';
  const auth_query_parameters = querystring.stringify({
    response_type: 'code',
    client_id: client_id,
    scope: scope,
    redirect_uri: redirect_uri,
  });

  res.redirect('https://accounts.spotify.com/authorize?' + auth_query_parameters);
});

app.get('/callback', async (req, res) => {
  const code = req.query.code || null;
  try {
    const token_response = await axios({
      method: 'post',
      url: 'https://accounts.spotify.com/api/token',
      data: querystring.stringify({
        grant_type: 'authorization_code',
        code: code,
        redirect_uri: redirect_uri,
      }),
      headers: {
        'content-type': 'application/x-www-form-urlencoded',
        Authorization:
          'Basic ' +
          Buffer.from(client_id + ':' + client_secret).toString('base64'),
      },
    });

    const access_token = token_response.data.access_token;
    const refresh_token = token_response.data.refresh_token;

    // Redirect to frontend with tokens
    res.redirect(`http://localhost:3000/?access_token=${access_token}&refresh_token=${refresh_token}`);
  } catch (error) {
    res.status(400).send('Error getting tokens');
  }
});

app.listen(port, () => {
  console.log(`Spotify auth backend listening at http://localhost:${port}`);
});
