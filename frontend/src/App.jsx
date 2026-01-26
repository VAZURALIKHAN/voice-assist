import React, { useState, useEffect, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Mic, MicOff, Settings, Volume2, Sparkles, Bot, Settings2Icon } from 'lucide-react';
import './App.css';

const App = () => {
  const [isListening, setIsListening] = useState(false);
  const [isProcessing, setIsProcessing] = useState(false);
  const [isSpeaking, setIsSpeaking] = useState(false);
  const [transcript, setTranscript] = useState('');
  const [messages, setMessages] = useState([]);
  const [showSettings, setShowSettings] = useState(false);
  const [statusText, setStatusText] = useState('Tap the mic to start');

  // Settings
  const [language, setLanguage] = useState('en-US');
  const [voiceSpeed, setVoiceSpeed] = useState(1.0);
  const [voicePitch, setVoicePitch] = useState(1.0);

  const recognitionRef = useRef(null);
  const silenceTimerRef = useRef(null);
  const finalTranscriptRef = useRef('');
  const messagesEndRef = useRef(null);

  // Auto-scroll to bottom
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  // Initialize speech recognition
  useEffect(() => {
    if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
      const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
      recognitionRef.current = new SpeechRecognition();

      recognitionRef.current.continuous = true;
      recognitionRef.current.interimResults = true;
      recognitionRef.current.lang = language;
      recognitionRef.current.maxAlternatives = 1;

      recognitionRef.current.onstart = () => {
        console.log('🎤 Listening...');
        setIsListening(true);
        setStatusText('Listening...');
      };

      recognitionRef.current.onresult = (event) => {
        let interimTranscript = '';
        let finalTranscript = '';

        for (let i = event.resultIndex; i < event.results.length; i++) {
          const transcriptText = event.results[i][0].transcript;
          if (event.results[i].isFinal) {
            finalTranscript += transcriptText + ' ';
          } else {
            interimTranscript += transcriptText;
          }
        }

        const currentText = finalTranscript || interimTranscript;
        setTranscript(currentText);

        if (finalTranscript) {
          finalTranscriptRef.current += finalTranscript;

          if (silenceTimerRef.current) {
            clearTimeout(silenceTimerRef.current);
          }

          silenceTimerRef.current = setTimeout(() => {
            const textToSend = finalTranscriptRef.current.trim();
            if (textToSend) {
              recognitionRef.current?.stop();
              setIsListening(false);
              finalTranscriptRef.current = '';
              setTranscript('');
              handleSend(textToSend);
            }
          }, 1000);
        }
      };

      recognitionRef.current.onend = () => {
        if (silenceTimerRef.current) {
          clearTimeout(silenceTimerRef.current);
          silenceTimerRef.current = null;
        }
        setIsListening(false);
        if (!isProcessing && !isSpeaking) {
          setStatusText('Tap the mic to start');
        }
      };

      recognitionRef.current.onerror = (event) => {
        console.error('Speech error:', event.error);
        if (event.error === 'not-allowed') {
          setStatusText('Microphone access denied');
        } else if (event.error !== 'no-speech') {
          setStatusText('Error occurred. Try again.');
        }
      };

      // Auto-start listening when app loads (with a small delay for initialization)
      const autoStartTimer = setTimeout(() => {
        try {
          recognitionRef.current?.start();
          setStatusText('Listening... Say something!');
        } catch (error) {
          console.log('Auto-start failed, waiting for user interaction');
          setStatusText('Tap the mic to start speaking');
        }
      }, 1000);

      return () => clearTimeout(autoStartTimer);
    }
  }, [language]);

  const toggleListening = () => {
    if (isSpeaking) {
      window.speechSynthesis.cancel();
      setIsSpeaking(false);
    }

    if (isListening) {
      if (silenceTimerRef.current) {
        clearTimeout(silenceTimerRef.current);
        silenceTimerRef.current = null;
      }
      recognitionRef.current?.stop();
      finalTranscriptRef.current = '';
      setIsListening(false);
      setStatusText('Tap the mic to start');
    } else {
      setTranscript('');
      finalTranscriptRef.current = '';
      try {
        recognitionRef.current?.start();
      } catch (error) {
        console.error('Start error:', error);
      }
    }
  };

  const [voices, setVoices] = useState([]);

  useEffect(() => {
    const loadVoices = () => {
      setVoices(window.speechSynthesis.getVoices());
    };
    loadVoices();
    window.speechSynthesis.onvoiceschanged = loadVoices;
  }, []);

  const speak = (text) => {
    if (!('speechSynthesis' in window)) return;

    window.speechSynthesis.cancel();
    setIsSpeaking(true);
    setStatusText('Speaking...');

    const utterance = new SpeechSynthesisUtterance(text);

    // Find best voice
    const preferredVoices = voices.filter(v =>
      v.lang.startsWith(language.split('-')[0]) && v.name.includes('Google')
    );
    if (preferredVoices.length > 0) {
      utterance.voice = preferredVoices[0];
    } else {
      const langVoices = voices.filter(v => v.lang.startsWith(language.split('-')[0]));
      if (langVoices.length > 0) utterance.voice = langVoices[0];
    }

    utterance.rate = voiceSpeed;
    utterance.pitch = voicePitch;

    utterance.onend = () => {
      setIsSpeaking(false);
      setStatusText('Ready for next question');

      // Auto-restart listening after response
      setTimeout(() => {
        try {
          finalTranscriptRef.current = '';
          setTranscript('');
          recognitionRef.current?.start();
        } catch (error) {
          console.error('Auto-restart error:', error);
          setStatusText('Tap the mic to continue');
        }
      }, 500);
    };

    utterance.onerror = () => {
      setIsSpeaking(false);
      setStatusText('Tap the mic to continue');
    };

    window.speechSynthesis.speak(utterance);
  };

  const handleSend = async (text) => {
    if (!text.trim()) return;

    setIsProcessing(true);
    setStatusText('Thinking...');
    setMessages(prev => [...prev, { type: 'user', text }]);

    try {
      const res = await fetch('http://localhost:8000/ask', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text }),
      });

      const data = await res.json();
      const botResponse = data.response;

      setMessages(prev => [...prev, { type: 'bot', text: botResponse }]);
      speak(botResponse);

      if (data.action === 'open_url' && data.url) {
        let targetName = '_blank';
        if (data.url.includes('youtube.com')) targetName = 'youtube_tab';
        else if (data.url.includes('google.com/maps')) targetName = 'maps_tab';
        else if (data.url.includes('google.com')) targetName = 'google_tab';
        else if (data.url.includes('spotify.com')) targetName = 'spotify_tab';
        window.open(data.url, targetName);
      }

      // Handle language change
      if (data.action === 'change_language' && data.language) {
        setLanguage(data.language);
        // Update speech recognition language
        if (recognitionRef.current) {
          recognitionRef.current.lang = data.language;
        }
      }
    } catch (error) {
      const errorMsg = "Sorry, I couldn't connect to the server. Please make sure the backend is running.";
      setMessages(prev => [...prev, { type: 'bot', text: errorMsg }]);
      speak(errorMsg);
    } finally {
      setIsProcessing(false);
      setTranscript('');
    }
  };

  // Determine orb state
  const getOrbState = () => {
    if (isSpeaking) return 'speaking';
    if (isProcessing) return 'processing';
    if (isListening) return 'listening';
    return 'idle';
  };

  return (
    <div className="app-container">
      <div className="blob blob-1"></div>
      <div className="blob blob-2"></div>
      <div className="blob blob-3"></div>

      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="main-card glass-morphism"
      >
        <header className="app-header">
          <div className="logo">
            < Bot size={20} className="Bot-icon" />
            <span>ZAZA</span>
          </div>
          < Settings2Icon
            size={20}
            className="setting-icon"
            onClick={() => setShowSettings(!showSettings)}
          />
        </header>

        {/* Settings Modal */}
        <AnimatePresence>
          {showSettings && (
            <motion.div
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              className="settings-overlay"
              onClick={() => setShowSettings(false)}
            >
              <motion.div
                initial={{ scale: 0.9, opacity: 0 }}
                animate={{ scale: 1, opacity: 1 }}
                exit={{ scale: 0.9, opacity: 0 }}
                className="settings-modal glass-morphism"
                onClick={(e) => e.stopPropagation()}
              >
                <h2>⚙️ Settings</h2>

                <div className="setting-group">
                  <label>Language</label>
                  <select
                    value={language}
                    onChange={(e) => setLanguage(e.target.value)}
                    className="setting-select"
                  >
                    <option value="en-US">English (US)</option>
                    <option value="en-GB">English (UK)</option>
                    <option value="es-ES">Spanish</option>
                    <option value="fr-FR">French</option>
                    <option value="de-DE">German</option>
                    <option value="hi-IN">Hindi</option>
                    <option value="ta-IN">Tamil</option>
                  </select>
                </div>

                <div className="setting-group">
                  <label>Voice Speed: {voiceSpeed.toFixed(1)}x</label>
                  <input
                    type="range"
                    min="0.5"
                    max="2.0"
                    step="0.1"
                    value={voiceSpeed}
                    onChange={(e) => setVoiceSpeed(parseFloat(e.target.value))}
                    className="setting-slider"
                  />
                </div>

                <div className="setting-group">
                  <label>Voice Pitch: {voicePitch.toFixed(1)}</label>
                  <input
                    type="range"
                    min="0.5"
                    max="2.0"
                    step="0.1"
                    value={voicePitch}
                    onChange={(e) => setVoicePitch(parseFloat(e.target.value))}
                    className="setting-slider"
                  />
                </div>

                <div className="setting-group">
                  <button
                    className="setting-button danger"
                    onClick={() => {
                      setMessages([]);
                      setShowSettings(false);
                    }}
                  >
                    🗑️ Clear Chat History
                  </button>
                </div>

                <button
                  className="close-settings"
                  onClick={() => setShowSettings(false)}
                >
                  Done
                </button>
              </motion.div>
            </motion.div>
          )}
        </AnimatePresence>

        <div className="chat-container">
          <AnimatePresence>
            {messages.length === 0 ? (
              <motion.div
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                exit={{ opacity: 0 }}
                className="welcome-screen"
              >
                <div className={`orb ${getOrbState()}`}>
                  <div className="orb-ring ring-1"></div>
                  <div className="orb-ring ring-2"></div>
                  <div className="orb-ring ring-3"></div>
                  <div className="orb-inner"></div>
                </div>
                <h2>Hi, I'm ZAZA!</h2>
                <p className="subtitle">{statusText}</p>
                <div className="suggestions-section">
                  <div className="suggestion-label">Ask me</div>
                  <div className="suggestions">
                    <span className="suggestion" onClick={() => handleSend("Tell me a joke")}>🎭 Tell me a joke</span>
                    <span className="suggestion" onClick={() => handleSend("What's the weather?")}>🌤️ Weather</span>
                    <span className="suggestion" onClick={() => handleSend("What time is it?")}>🕐 Time</span>
                  </div>
                </div>
                <div className="suggestions-section">
                  <div className="suggestion-label">Open Apps</div>
                  <div className="suggestions">
                    <span className="suggestion" onClick={() => handleSend("Open YouTube")}>▶️ YouTube</span>
                    <span className="suggestion" onClick={() => handleSend("Open Spotify")}>🎵 Spotify</span>
                    <span className="suggestion" onClick={() => handleSend("Open WhatsApp")}>💬 WhatsApp</span>
                    <span className="suggestion" onClick={() => handleSend("Open Instagram")}>📷 Instagram</span>
                  </div>
                </div>
              </motion.div>
            ) : (
              <div className="messages-list">
                {messages.map((msg, i) => (
                  <motion.div
                    key={i}
                    initial={{ opacity: 0, x: msg.type === 'user' ? 20 : -20 }}
                    animate={{ opacity: 1, x: 0 }}
                    className={`message-bubble ${msg.type}`}
                  >
                    {msg.text}
                    {msg.type === 'bot' && (
                      <button
                        className="replay-btn"
                        onClick={() => speak(msg.text)}
                        title="Speak again"
                      >
                        <Volume2 size={14} />
                      </button>
                    )}
                  </motion.div>
                ))}
                {isProcessing && (
                  <motion.div
                    initial={{ opacity: 0 }}
                    animate={{ opacity: 1 }}
                    className="message-bubble bot processing"
                  >
                    <div className="typing-indicator">
                      <span></span>
                      <span></span>
                      <span></span>
                    </div>
                  </motion.div>
                )}
                <div ref={messagesEndRef} />
              </div>
            )}
          </AnimatePresence>
        </div>

        <footer className="app-footer">
          <div className="status-bar">
            <span className={`status-dot ${getOrbState()}`}></span>
            <span className="status-text">{statusText}</span>
          </div>
          <div className="input-area glass-morphism">
            <input
              type="text"
              placeholder={isListening ? transcript || "Listening..." : "Tap the mic to talk..."}
              value={transcript}
              readOnly
              className={isListening ? 'listening' : ''}
            />
            <button
              className={`mic-btn ${isListening ? 'active' : ''} ${isSpeaking ? 'speaking' : ''}`}
              onClick={toggleListening}
              disabled={isProcessing}
            >
              {isListening ? <Mic size={24} /> : <MicOff size={24} />}
            </button>
          </div>
        </footer>
      </motion.div>
    </div>
  );
};

export default App;
