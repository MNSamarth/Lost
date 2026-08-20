# LostStories

## Overview

LostStories is a prototype creator-facing application for uploading audio, generating transcripts, extracting transcript entities, and attaching publishing metadata.

The implemented workflow uses a React frontend, a Node.js/Express API backed by MongoDB, and a separate Python/Flask transcription service. The repository also contains experimental Python implementations for alternate transcription, entity extraction, sentiment analysis, and entity-based recommendations.

## Architecture

The system is divided into four main areas:

- **React frontend:** Provides the login, creator dashboard, audio upload, and metadata editing screens.
- **Express API:** Accepts uploaded audio and album art, stores audio records and metadata in MongoDB, and exposes listing and transcript endpoints.
- **Flask transcription service:** Receives audio from the Express API, converts MP3 input to WAV when needed, transcribes it with Whisper, detects its language, and extracts English named entities with NLTK.
- **Processing experiments:** Standalone Python scripts explore Google Speech Recognition, Whisper, spaCy, NLTK, sentiment analysis, CSV output, and entity-overlap recommendations.

The browser calls the Express API at `http://localhost:5000`. Express forwards uploaded audio to the Flask service at `http://localhost:5001/transcribe`.

## Features

- Creator login screen and browser-local user identification
- Per-user creator dashboard
- MP3 and WAV upload interface with progress display
- Local file ingestion with Multer
- MongoDB audio and metadata records
- Whisper transcription and language detection
- English named-entity extraction
- Automatic conversion of extracted entities into initial tags
- Transcript retrieval and editing
- Album art, title, description, category, tags, and age-restriction metadata
- Experimental entity-based recommendation matching
- Alternate transcription and tagging experiments

## Tech Stack

### Frontend

- React 18 and Create React App
- React Router
- Axios
- Lucide React
- Tailwind configuration and utility-class styling

### Node.js API

- Express
- Mongoose and MongoDB
- Multer
- CORS
- dotenv
- FormData

### Python processing

- Flask and Flask-CORS
- OpenAI Whisper
- NLTK
- pydub
- SpeechRecognition
- spaCy

Firebase Auth and Firestore initialization code is present, but the current login workflow does not call Firebase.

## Key Workflows

### Creator publishing

The creator enters an email through the prototype login screen, opens the dashboard, uploads an audio file, and completes a metadata form. The form supports album art, title, description, transcript, tags, category, and age restriction.

### Audio ingestion

The React client sends audio and the stored creator email to the Express `/api/upload` endpoint. Multer writes the uploaded file to local storage, and Mongoose creates an audio record in MongoDB.

### Transcription and transcript processing

Express forwards the stored audio to Flask's `/transcribe` endpoint. Flask converts MP3 files to WAV when necessary and transcribes them with the Whisper `base` model. For English transcripts, NLTK groups named entities into names, places, dates, and other entities. Express flattens these groups into initial tags.

### Recommendation and classification

`trial.py` contains an experimental recommendation method that compares extracted entities with prior CSV records. It is not integrated with the web application. Creators can select Music, Podcast, or Audiobook as metadata; no automated content classifier is implemented.

### Location extraction

The processing scripts recognize place-name entities using NLTK `GPE`/`LOCATION` labels and, experimentally, spaCy `GPE`/`LOC` labels. The project does not implement coordinate lookup, geocoding, or GPS features.

### Moderation and verification

No moderation, verification, or administrative-review workflow was found. The age-restriction field is creator-selected.

### Creator and admin dashboards

The creator dashboard lists records associated with the email stored in the browser. No separate admin dashboard was found.

### Media storage

Audio and album-art files are stored on the local filesystem. Record metadata and local paths are stored in MongoDB. No AWS S3 implementation was found.

### Deployment

No Dockerfile, container configuration, CI workflow, or hosting configuration was found. The current implementation is configured for local development.

## Project Structure

```text
backend/
  server.js                Express API, MongoDB schema, and upload workflow
  transcription_api.py     Flask/Whisper transcription service
  lyrics.py                Alternate chunked speech-recognition implementation
public/                    Create React App public assets
src/
  components/
    AudioUpload.js         Audio upload interface
    Login.js               Prototype login screen
    MetadataForm.js        Publishing metadata form
    dashboard.js           Creator dashboard
  App.js                   Frontend routes
  firebase.js              Firebase initialization
tags.py                    Experimental Whisper/spaCy tagging
trial.py                   Experimental transcription and recommendation workflow
package.json               JavaScript dependency and script manifest
requirements.txt           Python dependencies inferred from source imports
tailwind.config.js         Tailwind content configuration
```

## Setup

### Prerequisites

- Node.js and npm
- Python 3
- MongoDB
- FFmpeg available on `PATH`

Install the recorded JavaScript dependencies:

```bash
npm install
```

The existing `package.json` does not directly declare every module imported by the backend and Firebase configuration. The source imports `express`, `dotenv`, `form-data`, `firebase`, and Tailwind-related tooling without listing all of them as direct dependencies. This should be reviewed before treating the project as production-ready.

Create and activate a Python virtual environment, then install the dependencies:

```bash
python -m venv .venv
python -m pip install -r requirements.txt
```

The experimental spaCy script also requires:

```bash
python -m spacy download en_core_web_sm
```

Copy `backend/.env.example` to `backend/.env` and provide a MongoDB connection URI.

Start the Flask transcription service from `backend/`:

```bash
python transcription_api.py
```

In another terminal, start the Express API from `backend/`:

```bash
node server.js
```

From the project root, start the React application:

```bash
npm start
```

## Environment Variables

- `MONGODB_URI` — MongoDB connection URI
- `PORT` — optional Express API port; defaults to `5000`

The Firebase API key placeholder in `src/firebase.js` must be replaced before Firebase initialization is used.

## Notes

- `backend/transcription_api.py` is the transcription implementation integrated with the Express upload workflow.
- `backend/lyrics.py`, `tags.py`, and `trial.py` are alternate or experimental implementations.
- An older Create React App scaffold existed in the original project directory but is not included here.
- The login screen stores the submitted email and password in browser local storage and does not authenticate against Firebase. It is prototype behavior, not production authentication.
- `src/App.test.js` is inherited from the original CRA test and does not reflect the current interface.
- No AWS/S3, Docker, admin dashboard, moderation service, or geocoding implementation was found.
