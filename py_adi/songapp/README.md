# Spotify Animated Website

This project is a very animated and responsive website that integrates with the Spotify API. It consists of a React frontend and a Node.js/Express backend for handling Spotify OAuth authentication.

## Features

- User authentication with Spotify OAuth
- Fetch and display user playlists with animations
- Responsive design for different screen sizes
- Deployable on platforms like Vercel (frontend) and Heroku/Render (backend)

## Setup Instructions

### Backend

1. Navigate to the `spotify-backend` directory:
   ```
   cd spotify-backend
   ```

2. Install dependencies:
   ```
   npm install
   ```

3. Create a `.env` file with the following variables:
   ```
   SPOTIFY_CLIENT_ID=your_spotify_client_id
   SPOTIFY_CLIENT_SECRET=your_spotify_client_secret
   REDIRECT_URI=http://localhost:8888/callback
   ```

4. Start the backend server:
   ```
   npm run dev
   ```

### Frontend

1. Navigate to the `spotify-frontend` directory:
   ```
   cd spotify-frontend
   ```

2. Install dependencies:
   ```
   npm install
   ```

3. Start the frontend development server:
   ```
   npm start
   ```

4. Open your browser and go to `http://localhost:3000`

## Deployment

- Deploy the frontend on Vercel or Netlify.
- Deploy the backend on Heroku, Render, or any Node.js hosting service.
- Update the `REDIRECT_URI` in the backend `.env` file to match your deployed frontend URL.

## Notes

- Make sure to register your app on the Spotify Developer Dashboard to get the client ID and secret.
- The backend handles the OAuth flow securely and passes the access token to the frontend.
