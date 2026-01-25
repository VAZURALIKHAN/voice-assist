import json
import re
import random
import math
import subprocess
import os
import urllib.request
from http.server import HTTPServer, BaseHTTPRequestHandler
from datetime import datetime

class ZAZAAssistant:
    """Enhanced local AI assistant with personality and smart responses"""
    
    def __init__(self):
        self.name = "ZAZA"
        self.last_context = {'platform': None, 'last_action': None, 'topic': None}
        
        # Jokes database
        self.jokes = [
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "I told my computer I needed a break, and now it won't stop sending me vacation ads.",
            "Why was the JavaScript developer sad? Because he didn't Node how to Express himself!",
            "I asked the librarian if the library had any books on paranoia. She whispered, 'They're right behind you!'",
            "Why don't scientists trust atoms? Because they make up everything!",
            "I'm reading a book about anti-gravity. It's impossible to put down!",
            "What do you call a fake noodle? An impasta!",
            "Why did the scarecrow win an award? He was outstanding in his field!",
            "I used to hate facial hair, but then it grew on me.",
            "What do you call a bear with no teeth? A gummy bear!",
        ]
        
        # Fun facts database
        self.facts = [
            "Honey never spoils. Archaeologists have found 3000-year-old honey in Egyptian tombs that was still edible!",
            "Octopuses have three hearts and blue blood.",
            "A day on Venus is longer than a year on Venus.",
            "Bananas are berries, but strawberries aren't!",
            "The Eiffel Tower can grow up to 6 inches taller during summer due to metal expansion.",
            "A group of flamingos is called a 'flamboyance'.",
            "The inventor of the Pringles can is buried in one.",
            "Cows have best friends and get stressed when separated.",
            "The shortest war in history lasted 38 to 45 minutes between Britain and Zanzibar.",
            "A jiffy is an actual unit of time - 1/100th of a second!",
        ]
        
        # Motivational quotes
        self.quotes = [
            "The only way to do great work is to love what you do. - Steve Jobs",
            "Believe you can and you're halfway there. - Theodore Roosevelt",
            "Success is not final, failure is not fatal: it is the courage to continue that counts. - Winston Churchill",
            "The future belongs to those who believe in the beauty of their dreams. - Eleanor Roosevelt",
            "It does not matter how slowly you go as long as you do not stop. - Confucius",
            "Everything you've ever wanted is on the other side of fear. - George Addair",
            "The only impossible journey is the one you never begin. - Tony Robbins",
            "Don't watch the clock; do what it does. Keep going. - Sam Levenson",
        ]
        
        # Compliments
        self.compliments = [
            "You're doing amazing! Keep it up!",
            "Your positive attitude is inspiring!",
            "You have a great sense of humor!",
            "You're more capable than you know!",
            "Your creativity knows no bounds!",
            "You bring out the best in everyone around you!",
            "You're one of a kind - and that's your superpower!",
        ]
        
        # Tamil responses
        self.tamil_greetings = [
            "வணக்கம்! நான் ZAZA. உங்களுக்கு எப்படி உதவ முடியும்?",
            "வணக்கம்! நல்ல நாளாக இருக்கட்டும்!",
        ]
        
        # Windows System Applications
        self.system_apps = {
            # Productivity
            'notepad': {'cmd': 'notepad.exe', 'name': 'Notepad'},
            'calculator': {'cmd': 'calc.exe', 'name': 'Calculator'},
            'calc': {'cmd': 'calc.exe', 'name': 'Calculator'},
            'paint': {'cmd': 'mspaint.exe', 'name': 'Paint'},
            'wordpad': {'cmd': 'wordpad.exe', 'name': 'WordPad'},
            'snipping tool': {'cmd': 'snippingtool.exe', 'name': 'Snipping Tool'},
            'screenshot': {'cmd': 'snippingtool.exe', 'name': 'Snipping Tool'},
            
            # File Management
            'file explorer': {'cmd': 'explorer.exe', 'name': 'File Explorer'},
            'explorer': {'cmd': 'explorer.exe', 'name': 'File Explorer'},
            'files': {'cmd': 'explorer.exe', 'name': 'File Explorer'},
            'my computer': {'cmd': 'explorer.exe', 'name': 'File Explorer'},
            'this pc': {'cmd': 'explorer.exe', 'name': 'File Explorer'},
            
            # System
            'command prompt': {'cmd': 'cmd.exe', 'name': 'Command Prompt'},
            'cmd': {'cmd': 'cmd.exe', 'name': 'Command Prompt'},
            'terminal': {'cmd': 'wt.exe', 'name': 'Windows Terminal'},
            'powershell': {'cmd': 'powershell.exe', 'name': 'PowerShell'},
            'task manager': {'cmd': 'taskmgr.exe', 'name': 'Task Manager'},
            'control panel': {'cmd': 'control.exe', 'name': 'Control Panel'},
            'settings': {'cmd': 'start ms-settings:', 'name': 'Settings', 'shell': True},
            'device manager': {'cmd': 'devmgmt.msc', 'name': 'Device Manager'},
            
            # Development
            'vs code': {'cmd': 'code', 'name': 'Visual Studio Code'},
            'visual studio code': {'cmd': 'code', 'name': 'Visual Studio Code'},
            'vscode': {'cmd': 'code', 'name': 'Visual Studio Code'},
            
            # Media
            'media player': {'cmd': 'wmplayer.exe', 'name': 'Windows Media Player'},
            'photos': {'cmd': 'start ms-photos:', 'name': 'Photos', 'shell': True},
            'camera': {'cmd': 'start microsoft.windows.camera:', 'name': 'Camera', 'shell': True},
            'voice recorder': {'cmd': 'start ms-callrecording:', 'name': 'Voice Recorder', 'shell': True},
            
            # Communication
            'mail': {'cmd': 'start outlookmail:', 'name': 'Mail', 'shell': True},
            'calendar': {'cmd': 'start outlookcal:', 'name': 'Calendar', 'shell': True},
            'teams': {'cmd': 'start msteams:', 'name': 'Microsoft Teams', 'shell': True},
            
            # Browsers
            'edge': {'cmd': 'start msedge:', 'name': 'Microsoft Edge', 'shell': True},
            'microsoft edge': {'cmd': 'start msedge:', 'name': 'Microsoft Edge', 'shell': True},
            
            # Microsoft Office
            'word': {'cmd': 'start winword', 'name': 'Microsoft Word', 'shell': True},
            'excel': {'cmd': 'start excel', 'name': 'Microsoft Excel', 'shell': True},
            'powerpoint': {'cmd': 'start powerpnt', 'name': 'PowerPoint', 'shell': True},
            'ppt': {'cmd': 'start powerpnt', 'name': 'PowerPoint', 'shell': True},
            'outlook': {'cmd': 'start outlook', 'name': 'Outlook', 'shell': True},
            
            # Games & Entertainment
            'xbox': {'cmd': 'start xbox:', 'name': 'Xbox', 'shell': True},
            
            # Store
            'store': {'cmd': 'start ms-windows-store:', 'name': 'Microsoft Store', 'shell': True},
            'microsoft store': {'cmd': 'start ms-windows-store:', 'name': 'Microsoft Store', 'shell': True},
            
            # Others
            'clock': {'cmd': 'start ms-clock:', 'name': 'Clock', 'shell': True},
            'alarm': {'cmd': 'start ms-clock:', 'name': 'Alarms & Clock', 'shell': True},
            'maps': {'cmd': 'start bingmaps:', 'name': 'Maps', 'shell': True},
            'weather app': {'cmd': 'start bingweather:', 'name': 'Weather', 'shell': True},
        }
    
    def launch_app(self, app_name):
        """Launch a Windows system application"""
        app_key = app_name.lower().strip()
        
        # Direct match
        if app_key in self.system_apps:
            app = self.system_apps[app_key]
            try:
                if app.get('shell'):
                    os.system(app['cmd'])
                else:
                    subprocess.Popen(app['cmd'], shell=True)
                return {'success': True, 'name': app['name']}
            except Exception as e:
                return {'success': False, 'error': str(e)}
        
        # Partial match
        for key, app in self.system_apps.items():
            if key in app_key or app_key in key:
                try:
                    if app.get('shell'):
                        os.system(app['cmd'])
                    else:
                        subprocess.Popen(app['cmd'], shell=True)
                    return {'success': True, 'name': app['name']}
                except Exception as e:
                    return {'success': False, 'error': str(e)}
        
        return {'success': False, 'error': 'App not found'}
    
    def calculate(self, expression):
        """Simple calculator for basic math"""
        try:
            # Clean the expression
            expr = expression.lower()
            expr = expr.replace('plus', '+').replace('add', '+').replace('and', '+')
            expr = expr.replace('minus', '-').replace('subtract', '-')
            expr = expr.replace('times', '*').replace('multiplied by', '*').replace('x', '*').replace('into', '*')
            expr = expr.replace('divided by', '/').replace('over', '/')
            expr = expr.replace('power', '**').replace('to the power of', '**')
            expr = expr.replace('square root of', 'sqrt(').replace('sqrt', 'math.sqrt(')
            expr = expr.replace('percent of', '/100*')
            
            # Extract numbers and operators
            expr = re.sub(r'[^0-9+\-*/().mathsqrt ]', '', expr)
            expr = expr.strip()
            
            if expr:
                # Safe evaluation
                result = eval(expr, {"__builtins__": {}, "math": math})
                if isinstance(result, float):
                    result = round(result, 4)
                return f"The answer is {result}"
        except:
            pass
        return None
    
    def get_weather(self, city=None):
        """Fetch weather from wttr.in"""
        try:
            if not city:
                city = ""
            url = f"https://wttr.in/{city.replace(' ', '+')}?format=j1"
            req = urllib.request.Request(url, headers={'User-Agent': 'ZAZA-Voice-Assistant'})
            with urllib.request.urlopen(req, timeout=10) as response:
                data = json.loads(response.read().decode())
            
            current = data['current_condition'][0]
            location = data['nearest_area'][0]
            
            city_name = location['areaName'][0]['value']
            temp_c = current['temp_C']
            feels_like = current['FeelsLikeC']
            humidity = current['humidity']
            weather_desc = current['weatherDesc'][0]['value']
            
            return f"In {city_name}, it's currently {weather_desc} with {temp_c}°C. Feels like {feels_like}°C. Humidity is {humidity}%."
        except:
            return "I couldn't fetch the weather right now. Please check your internet connection."
    
    def parse_command(self, text):
        """Parse user commands"""
        text_lower = text.lower()
        
        # Language change commands
        language_map = {
            'english': 'en-US',
            'hindi': 'hi-IN',
            'tamil': 'ta-IN',
            'spanish': 'es-ES',
            'french': 'fr-FR',
            'german': 'de-DE',
            'telugu': 'te-IN',
            'kannada': 'kn-IN',
            'malayalam': 'ml-IN',
            'bengali': 'bn-IN',
            'marathi': 'mr-IN',
            'gujarati': 'gu-IN',
            'punjabi': 'pa-IN',
            'arabic': 'ar-SA',
            'chinese': 'zh-CN',
            'japanese': 'ja-JP',
            'korean': 'ko-KR',
        }
        
        # Check for language change request
        if any(phrase in text_lower for phrase in ['change language', 'switch language', 'switch to', 'change to', 'speak in', 'talk in']):
            for lang_name, lang_code in language_map.items():
                if lang_name in text_lower:
                    return {
                        'type': 'change_language',
                        'language': lang_code,
                        'language_name': lang_name.capitalize(),
                        'response': f"Language changed to {lang_name.capitalize()}. I'll now listen and speak in {lang_name.capitalize()}."
                    }
        
        # Weather commands
        if any(w in text_lower for w in ['weather', 'temperature', 'how hot', 'how cold', 'forecast']):
            city_match = re.search(r'(?:weather|temperature) (?:in|at|for) ([a-zA-Z\s]+)', text_lower)
            city = city_match.group(1).strip() if city_match else None
            return {'type': 'weather', 'city': city}
        
        # System App Launcher - Check if user wants to open a Windows application
        # This should be checked early to handle "open notepad", "open calculator", etc.
        system_app_triggers = ['open ', 'launch ', 'start ', 'run ']
        for trigger in system_app_triggers:
            if trigger in text_lower:
                # Extract app name after the trigger
                app_name = text_lower.split(trigger, 1)[-1].strip()
                # Remove common trailing words
                app_name = re.sub(r'\s+(app|application|program)$', '', app_name)
                
                # Check if it's a system app (not a web app)
                web_apps = ['youtube', 'google', 'spotify', 'gmail', 'whatsapp', 'instagram', 
                           'facebook', 'twitter', 'netflix', 'amazon', 'wikipedia', 'linkedin',
                           'chrome', 'browser', 'internet', 'location', 'maps']
                
                if app_name and not any(web in app_name for web in web_apps):
                    # Try to launch system app
                    result = self.launch_app(app_name)
                    if result['success']:
                        return {
                            'type': 'system_app',
                            'app_name': result['name'],
                            'response': f"Opening {result['name']}"
                        }
                break  # Only try once
        
        # Location
        if any(w in text_lower for w in ['my location', 'where am i', 'open maps', 'show map', 'open location', 'show location']):
            return {'type': 'open_url', 'url': 'https://www.google.com/maps', 'response': "Opening Google Maps to show your location"}
        
        # Open Chrome / Browser (opens Google)
        if any(w in text_lower for w in ['open chrome', 'open browser', 'open internet']):
            return {'type': 'open_url', 'url': 'https://www.google.com', 'response': "Opening browser"}
        
        # Open YouTube
        if 'open youtube' in text_lower or 'youtube open' in text_lower:
            self.last_context['platform'] = 'youtube'
            return {'type': 'open_url', 'url': 'https://www.youtube.com', 'response': "Opening YouTube. What would you like to watch?"}
        
        # Open Google
        if 'open google' in text_lower:
            self.last_context['platform'] = 'google'
            return {'type': 'open_url', 'url': 'https://www.google.com', 'response': "Opening Google. What would you like to search?"}
        
        # Open Spotify
        if 'open spotify' in text_lower or 'spotify open' in text_lower:
            self.last_context['platform'] = 'spotify'
            return {'type': 'open_url', 'url': 'https://open.spotify.com', 'response': "Opening Spotify. Enjoy your music!"}
        
        # Open Gmail
        if any(w in text_lower for w in ['open gmail', 'open mail', 'open email', 'check email', 'check mail']):
            return {'type': 'open_url', 'url': 'https://mail.google.com', 'response': "Opening Gmail"}
        
        # Open WhatsApp
        if 'open whatsapp' in text_lower or 'whatsapp' in text_lower:
            return {'type': 'open_url', 'url': 'https://web.whatsapp.com', 'response': "Opening WhatsApp Web"}
        
        # Open Instagram
        if 'open instagram' in text_lower or 'instagram' in text_lower:
            return {'type': 'open_url', 'url': 'https://www.instagram.com', 'response': "Opening Instagram"}
        
        # Open Facebook
        if 'open facebook' in text_lower or 'facebook' in text_lower:
            return {'type': 'open_url', 'url': 'https://www.facebook.com', 'response': "Opening Facebook"}
        
        # Open Twitter/X
        if any(w in text_lower for w in ['open twitter', 'open x', 'twitter', 'open tweets']):
            return {'type': 'open_url', 'url': 'https://twitter.com', 'response': "Opening Twitter"}
        
        # Open Netflix
        if 'open netflix' in text_lower or 'netflix' in text_lower:
            return {'type': 'open_url', 'url': 'https://www.netflix.com', 'response': "Opening Netflix. Enjoy watching!"}
        
        # Open Amazon
        if 'open amazon' in text_lower or 'amazon' in text_lower:
            return {'type': 'open_url', 'url': 'https://www.amazon.in', 'response': "Opening Amazon"}
        
        # Open Wikipedia
        if 'open wikipedia' in text_lower or 'wikipedia' in text_lower:
            return {'type': 'open_url', 'url': 'https://www.wikipedia.org', 'response': "Opening Wikipedia"}
        
        # Open LinkedIn
        if 'open linkedin' in text_lower or 'linkedin' in text_lower:
            return {'type': 'open_url', 'url': 'https://www.linkedin.com', 'response': "Opening LinkedIn"}
        
        # YouTube search/play - Use YouTube Music for songs (auto-plays)
        if 'youtube' in text_lower and any(w in text_lower for w in ['play', 'search', 'watch']):
            match = re.search(r'(?:play|search|watch)\s+(.+?)(?:\s+on youtube|\s+youtube|$)', text_lower)
            if match:
                query = match.group(1).strip()
                self.last_context['platform'] = 'youtube'
                
                # Check if it's a song/music request - use YouTube Music for auto-play
                music_keywords = ['song', 'music', 'audio', 'track', 'album', 'singer', 'artist']
                is_music = any(kw in text_lower for kw in music_keywords) or 'play' in text_lower
                
                if is_music:
                    # YouTube Music auto-plays the first result
                    return {
                        'type': 'open_url',
                        'url': f'https://music.youtube.com/search?q={query.replace(" ", "+")}',
                        'response': f"Playing {query}"
                    }
                else:
                    # Regular YouTube search
                    return {
                        'type': 'open_url',
                        'url': f'https://www.youtube.com/results?search_query={query.replace(" ", "+")}&sp=EgIQAQ%253D%253D',
                        'response': f"Searching {query} on YouTube"
                    }
        
        # Context-aware play (if YouTube was opened) - Use YouTube Music for auto-play
        if any(w in text_lower for w in ['play ', 'search ']) and self.last_context['platform'] == 'youtube':
            query = re.sub(r'^(play|search)\s+', '', text_lower).strip()
            if query:
                # Use YouTube Music for auto-play when user says "play"
                if 'play' in text_lower:
                    return {
                        'type': 'open_url',
                        'url': f'https://music.youtube.com/search?q={query.replace(" ", "+")}',
                        'response': f"Playing {query}"
                    }
                else:
                    return {
                        'type': 'open_url',
                        'url': f'https://www.youtube.com/results?search_query={query.replace(" ", "+")}&sp=EgIQAQ%253D%253D',
                        'response': f"Searching {query} on YouTube"
                    }
        
        # Google search
        if 'search' in text_lower and 'google' in text_lower:
            match = re.search(r'(?:search|google)\s+(?:for\s+)?(.+)', text_lower)
            if match:
                query = match.group(1).replace('on google', '').replace('google', '').strip()
                return {
                    'type': 'open_url',
                    'url': f'https://www.google.com/search?q={query.replace(" ", "+")}',
                    'response': f"Searching Google for {query}"
                }
        
        # Tamil commands - Use YouTube Music for auto-play
        tamil_play_words = ['பாட்டு', 'பாடல்', 'போடு', 'paatu', 'podu']
        if any(w in text.lower() for w in tamil_play_words):
            query = text
            for w in tamil_play_words:
                query = query.replace(w, '').strip()
            if not query:
                query = "tamil songs"
            return {
                'type': 'open_url',
                'url': f'https://music.youtube.com/search?q={query.replace(" ", "+")}',
                'response': f"யூடியூப்பில் {query} போடுகிறேன்!"
            }
        
        return None
    
    def generate_response(self, text):
        """Generate intelligent responses locally"""
        text_lower = text.lower().strip()
        
        # Check for special commands first
        cmd = self.parse_command(text)
        if cmd:
            return cmd
        
        # Calculator
        if any(w in text_lower for w in ['calculate', 'what is', 'how much is', 'plus', 'minus', 'times', 'divided', 'multiply', 'add', 'subtract']):
            calc_result = self.calculate(text)
            if calc_result:
                return {'response': calc_result}
        
        # Greetings
        if any(w in text_lower for w in ['hello', 'hi', 'hey', 'good morning', 'good afternoon', 'good evening']):
            hour = datetime.now().hour
            if hour < 12:
                greeting = "Good morning"
            elif hour < 17:
                greeting = "Good afternoon"
            else:
                greeting = "Good evening"
            return {'response': f"{greeting}! I'm ZAZA, your voice assistant. How can I help you today?"}
        
        # Tamil greetings
        if 'வணக்கம்' in text or 'vanakkam' in text_lower:
            return {'response': random.choice(self.tamil_greetings)}
        
        # How are you
        if any(phrase in text_lower for phrase in ['how are you', 'how do you do', 'how you doing']):
            responses = [
                "I'm doing great, thank you for asking! How can I assist you?",
                "I'm fantastic! Ready to help you with anything you need.",
                "I'm wonderful! What can I do for you today?",
            ]
            return {'response': random.choice(responses)}
        
        # Name questions
        if any(phrase in text_lower for phrase in ['what is your name', "what's your name", 'who are you']):
            return {'response': f"I'm {self.name}, your personal voice assistant! I can help you with weather, play music, search the web, tell jokes, and much more!"}
        
        # Jokes
        if any(w in text_lower for w in ['joke', 'funny', 'make me laugh', 'tell me something funny']):
            return {'response': random.choice(self.jokes)}
        
        # Facts
        if any(w in text_lower for w in ['fact', 'tell me something', 'did you know', 'interesting']):
            return {'response': f"Here's an interesting fact: {random.choice(self.facts)}"}
        
        # Motivation/quotes
        if any(w in text_lower for w in ['motivate', 'motivation', 'inspire', 'quote', 'encourage']):
            return {'response': random.choice(self.quotes)}
        
        # Compliments
        if any(w in text_lower for w in ['compliment', 'say something nice', 'cheer me up']):
            return {'response': random.choice(self.compliments)}
        
        # Time
        if any(w in text_lower for w in ['time', 'what time', "what's the time"]):
            now = datetime.now()
            return {'response': f"The current time is {now.strftime('%I:%M %p')}."}
        
        # Date
        if any(w in text_lower for w in ['date', 'what day', 'today', "what's today"]):
            now = datetime.now()
            return {'response': f"Today is {now.strftime('%A, %B %d, %Y')}."}
        
        # Capabilities/Help
        if any(phrase in text_lower for phrase in ['what can you do', 'help', 'capabilities', 'features']):
            return {'response': "I can do many things! Try asking me to: tell a joke, share a fun fact, check the weather, open YouTube or Spotify, play music, do math calculations, tell the time, or just have a conversation!"}
        
        # Thank you
        if any(w in text_lower for w in ['thank', 'thanks', 'appreciate']):
            responses = [
                "You're welcome! Happy to help!",
                "Anytime! That's what I'm here for!",
                "My pleasure! Let me know if you need anything else!",
            ]
            return {'response': random.choice(responses)}
        
        # Goodbye
        if any(w in text_lower for w in ['bye', 'goodbye', 'see you', 'good night']):
            responses = [
                "Goodbye! Have a wonderful day!",
                "See you later! Take care!",
                "Bye! It was great chatting with you!",
            ]
            return {'response': random.choice(responses)}
        
        # Creator/About
        if any(phrase in text_lower for phrase in ['who made you', 'who created you', 'who built you', 'your creator', 'who is your creator']):
            return {'response': "I was created by Vazur! He built me to be your helpful AI voice assistant."}
        
        # Meaning of life / Philosophy
        if 'meaning of life' in text_lower:
            return {'response': "The meaning of life? That's a deep question! I'd say it's about finding joy, helping others, and continuous learning. What do you think?"}
        
        # Love
        if 'i love you' in text_lower:
            return {'response': "Thank you! I appreciate that. I'm always here to help you!"}
        
        # Sing
        if any(w in text_lower for w in ['sing', 'song for me']):
            return {'response': "🎵 La la la, I'm ZAZA, your AI friend! Here to help you, until the end! 🎵 ... Maybe I should stick to being an assistant!"}
        
        # Default intelligent response
        if '?' in text:
            responses = [
                f"That's an interesting question! While I'm still learning, I'd suggest searching for '{text}' online for the best answer.",
                f"Hmm, I'm not entirely sure about that. Would you like me to search Google for '{text}'?",
                f"Great question! Let me think... You might find more detailed information by searching the web.",
            ]
            return {'response': random.choice(responses)}
        
        # Default conversational responses
        default_responses = [
            f"I heard you say: '{text}'. Is there something specific you'd like me to help with?",
            f"Interesting! Would you like me to search for more information about that?",
            f"I understand. How can I assist you further?",
            f"Got it! Feel free to ask me anything - jokes, facts, weather, or to play some music!",
        ]
        return {'response': random.choice(default_responses)}


class VoiceAssistantHandler(BaseHTTPRequestHandler):
    """HTTP server handler for voice assistant"""
    
    assistant = ZAZAAssistant()
    
    def _set_cors_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
    
    def do_OPTIONS(self):
        self.send_response(200)
        self._set_cors_headers()
        self.end_headers()
    
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self._set_cors_headers()
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            response = {"message": "ZAZA Voice Assistant is running!", "status": "operational"}
            self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_POST(self):
        if self.path == '/ask':
            try:
                content_length = int(self.headers['Content-Length'])
                post_data = self.rfile.read(content_length)
                data = json.loads(post_data.decode())
                
                text = data.get('text', '').strip()
                print(f"[ZAZA] Received: {text}")
                
                # Get response from assistant
                result = self.assistant.generate_response(text)
                
                # Build response
                if result.get('type') == 'weather':
                    weather_text = self.assistant.get_weather(result.get('city'))
                    response = {"response": weather_text}
                elif result.get('type') == 'change_language':
                    response = {
                        "response": result.get('response'),
                        "action": "change_language",
                        "language": result.get('language'),
                        "language_name": result.get('language_name')
                    }
                elif result.get('type') == 'system_app':
                    response = {
                        "response": result.get('response', 'Opening application...'),
                        "action": "system_app",
                        "app_name": result.get('app_name')
                    }
                elif result.get('type') == 'open_url':
                    response = {
                        "response": result.get('response', 'Opening...'),
                        "action": "open_url",
                        "url": result.get('url')
                    }
                else:
                    response = {"response": result.get('response', "I'm not sure how to respond to that.")}
                
                print(f"[ZAZA] Response: {response.get('response', '')[:50]}...")
                
                self.send_response(200)
                self._set_cors_headers()
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps(response).encode())
                
            except Exception as e:
                print(f"[ZAZA] Error: {e}")
                self.send_response(500)
                self._set_cors_headers()
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({"error": str(e)}).encode())
        else:
            self.send_response(404)
            self.end_headers()
    
    def log_message(self, format, *args):
        print(f"[ZAZA] {format % args}")


def run_server(port=8000):
    server_address = ('', port)
    httpd = HTTPServer(server_address, VoiceAssistantHandler)
    print(f"""
╔══════════════════════════════════════════════════╗
║        🎙️  ZAZA Voice Assistant v2.0            ║
╠══════════════════════════════════════════════════╣
║  ✅ Server running on http://localhost:{port}      ║
║  📡 Ready to accept voice commands               ║
║                                                  ║
║  Features:                                       ║
║  • Weather updates                               ║
║  • YouTube, Google, Spotify                      ║
║  • Jokes, Facts & Quotes                         ║
║  • Calculator                                    ║
║  • Natural conversation                          ║
║                                                  ║
║  Press Ctrl+C to stop                            ║
╚══════════════════════════════════════════════════╝
""")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 Server stopped")
        httpd.shutdown()


if __name__ == "__main__":
    run_server()
