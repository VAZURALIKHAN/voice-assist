# Voice Assistant

A modern voice assistant application with a React frontend and Python backend, featuring speech recognition, text-to-speech, and various AI-powered capabilities.

## Features

- 🎤 Voice recognition and speech-to-text
- 🔊 Text-to-speech responses
- 🤖 AI-powered conversational interface
- 🎨 Modern, responsive UI built with React
- 🌐 Real-time communication between frontend and backend

## Project Structure

```
voice-assistant/
├── backend/              # Python Flask backend
│   ├── server.py        # Flask server
│   ├── assistant_logic.py  # Voice assistant logic
│   └── requirements.txt # Python dependencies
├── frontend/            # React + Vite frontend
│   ├── src/            # Source files
│   ├── public/         # Static assets
│   └── package.json    # Node dependencies
└── README.md           # This file
```

## Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- npm or yarn

## Installation

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
```

3. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

4. Install Python dependencies:
```bash
pip install -r requirements.txt
```

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install Node dependencies:
```bash
npm install
```

## Running the Application

### Start the Backend Server

```bash
cd backend
python server.py
```

The backend server will start on `http://localhost:5000`

### Start the Frontend Development Server

In a new terminal:

```bash
cd frontend
npm run dev
```

The frontend will start on `http://localhost:5173` (or another port if 5173 is busy)

## Building for Production

### Frontend Build

```bash
cd frontend
npm run build
```

This will create an optimized production build in the `frontend/dist` directory.

## Technologies Used

### Frontend
- React 19
- Vite
- Lucide React (icons)
- Modern CSS

### Backend
- Python
- Flask
- SpeechRecognition
- pyttsx3 (Text-to-Speech)
- PyAudio
- Wikipedia API
- PyJokes

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is open source and available under the MIT License.

## Support

For issues, questions, or contributions, please open an issue on GitHub.
