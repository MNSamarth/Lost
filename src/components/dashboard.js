import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import axios from 'axios';

// Custom Card component to replace shadcn/ui
const Card = ({ children, className }) => (
  <div className={`rounded-lg shadow-lg ${className}`}>
    {children}
  </div>
);

// CSS styles to include in your project
const styles = `
.dashboard-container {
  min-height: 100vh;
  background-color: black;
  padding: 2rem;
}

.welcome-section {
  margin-bottom: 2rem;
}

.welcome-title {
  font-size: 2.5rem;
  font-weight: bold;
  color: #f97316;
  margin-bottom: 0.5rem;
}

.welcome-subtitle {
  color: #fdba74;
}

.upload-button {
  background-color: #f97316;
  color: black;
  font-weight: bold;
  padding: 0.75rem 1.5rem;
  border-radius: 0.5rem;
  margin-bottom: 2rem;
  border: none;
  cursor: pointer;
  transition: background-color 0.3s;
}

.upload-button:hover {
  background-color: #ea580c;
}

.audio-grid {
  display: grid;
  gap: 1rem;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
}

.audio-card {
  background-color: #111827;
  border: 1px solid #f97316;
  padding: 1rem;
  border-radius: 0.5rem;
}

.audio-card-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.audio-title {
  color: #f97316;
  font-weight: 600;
  margin-bottom: 0.5rem;
}

.audio-date {
  color: #fdba74;
  font-size: 0.875rem;
}

.play-button {
  color: #f97316;
  background: none;
  border: none;
  cursor: pointer;
}

.play-button:hover {
  color: #ea580c;
}

.empty-state {
  text-align: center;
  color: #fdba74;
  margin-top: 2rem;
}

.loading-state {
  text-align: center;
  color: #fdba74;
  margin-top: 2rem;
}

.error-message {
  background-color: #dc2626;
  color: white;
  padding: 1rem;
  border-radius: 0.5rem;
  margin-bottom: 1rem;
  text-align: center;
}
`;

const Dashboard = () => {
  const [username, setUsername] = useState('');
  const [audioFiles, setAudioFiles] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const navigate = useNavigate();

  useEffect(() => {
    const fetchUserAudios = async () => {
      try {
        const storedEmail = localStorage.getItem('userEmail');
        setUsername(storedEmail || 'User');

        if (!storedEmail) {
          setError('No user email found. Please log in again.');
          return;
        }

        const response = await axios.get(`http://localhost:5000/api/audios/user/${encodeURIComponent(storedEmail)}`);
        
        const formattedAudios = response.data.map(audio => ({
          id: audio._id,
          name: audio.metadata?.title || audio.filename,
          uploadDate: new Date(audio.uploadDate).toLocaleDateString(),
          description: audio.metadata?.description,
          path: audio.path
        }));

        setAudioFiles(formattedAudios);
      } catch (err) {
        console.error('Error fetching audio files:', err);
        setError('Failed to load your audio files. Please try again later.');
      } finally {
        setLoading(false);
      }
    };

    fetchUserAudios();
  }, []);

  const handleUploadClick = () => {
    navigate('/upload');
  };

  const handlePlayClick = (audioPath) => {
    // You can implement audio playback functionality here
    console.log('Playing audio:', audioPath);
  };

  return (
    <>
      <style>{styles}</style>
      <div className="dashboard-container">
        {error && (
          <div className="error-message">
            {error}
          </div>
        )}
        
        {/* Welcome Section */}
        <div className="welcome-section">
          <h1 className="welcome-title">
            Welcome, {username}!
          </h1>
          <p className="welcome-subtitle">
            Manage your audio files and upload new content
          </p>
        </div>

        {/* Upload Button */}
        <button
          onClick={handleUploadClick}
          className="upload-button"
        >
          Upload Audio
        </button>

        {loading ? (
          <div className="loading-state">
            <p>Loading your audio files...</p>
          </div>
        ) : (
          <>
            {/* Audio Files List */}
            <div className="audio-grid">
              {audioFiles.map((audio) => (
                <Card key={audio.id} className="audio-card">
                  <div className="audio-card-content">
                    <div>
                      <h3 className="audio-title">{audio.name}</h3>
                      <p className="audio-date">
                        Uploaded on: {audio.uploadDate}
                      </p>
                      {audio.description && (
                        <p style={{ color: '#9ca3af', marginTop: '0.5rem', fontSize: '0.875rem' }}>
                          {audio.description}
                        </p>
                      )}
                    </div>
                    {/* <button
                      className="play-button"
                      onClick={() => handlePlayClick(audio.path)}
                    >
                      Play
                    </button> */}
                  </div>
                </Card>
              ))}
            </div>

            {/* Empty State */}
            {audioFiles.length === 0 && (
              <div className="empty-state">
                <p>You haven't uploaded any audio files yet.</p>
                <p>Click the Upload Audio button to get started!</p>
              </div>
            )}
          </>
        )}
      </div>
    </>
  );
};

export default Dashboard;