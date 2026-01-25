# Translator Module for ZAZA Voice Assistant
# Handles multi-language command detection and translation

class Translator:
    """Handles language detection and command translation"""
    
    # Tamil commands mapping (script and romanized) -> English action
    TAMIL_COMMANDS = {
        # Play song commands
        'play_song': [
            'பாட்டு போடு', 'பாடல் போடு', 'பாட்டு பாடு', 'இசை போடு',  # Tamil script
            'paatu podu', 'paadal podu', 'pattu podu', 'isai podu',  # Romanized
            'song podu', 'music podu', 'paatu play'
        ],
        
        # Open YouTube commands
        'open_youtube': [
            'யூடியூப் திற', 'யூட்யூப் ஓபன்',  # Tamil script
            'youtube thira', 'youtube open podu'  # Romanized
        ],
        
        # Open Google commands
        'open_google': [
            'கூகுள் திற', 'கூகிள் ஓபன்',  # Tamil script
            'google thira', 'google open podu'  # Romanized
        ],
        
        # Weather commands
        'weather': [
            'வானிலை', 'வெப்பநிலை', 'மழை வருமா',  # Tamil script
            'vanilai', 'weather enna', 'mazhai varuma'  # Romanized
        ],
        
        # Time commands
        'time': [
            'நேரம் என்ன', 'மணி என்ன', 'என்ன நேரம்',  # Tamil script
            'neram enna', 'mani enna', 'time enna'  # Romanized
        ],
        
        # Date commands
        'date': [
            'தேதி என்ன', 'இன்று என்ன தேதி',  # Tamil script
            'thedi enna', 'inru enna thedi', 'date enna'  # Romanized
        ],
        
        # Location commands
        'location': [
            'இடம் காட்டு', 'லொகேஷன் திற', 'எங்கே இருக்கேன்',  # Tamil script
            'idam kaattu', 'location thira', 'enga irukken'  # Romanized
        ],
        
        # Greetings
        'greeting': [
            'வணக்கம்', 'ஹலோ', 'ஹாய்',  # Tamil script
            'vanakkam', 'hello', 'hai'  # Romanized
        ],
        
        # How are you
        'how_are_you': [
            'எப்படி இருக்கீங்க', 'எப்படி இருக்கிறீர்கள்', 'நலமா',  # Tamil script
            'eppadi irukeenga', 'eppadi irukkeenga', 'nalama'  # Romanized
        ],
        
        # Thank you
        'thank_you': [
            'நன்றி', 'தேங்க்ஸ்',  # Tamil script
            'nandri', 'thanks'  # Romanized
        ],
        
        # Help
        'help': [
            'உதவி', 'என்ன செய்ய முடியும்',  # Tamil script
            'udhavi', 'enna seyya mudiyum', 'help'  # Romanized
        ]
    }
    
    # Tamil responses
    TAMIL_RESPONSES = {
        'greeting': "வணக்கம்! நான் உங்களுக்கு எப்படி உதவ முடியும்?",
        'how_are_you': "நான் நன்றாக இருக்கிறேன்! நன்றி. நான் உங்களுக்கு எப்படி உதவ முடியும்?",
        'thank_you': "உங்களுக்கு நன்றி! வேறு எதாவது உதவி வேணுமா?",
        'help': "நான் Google, YouTube, Spotify திறக்க உதவ முடியும். வானிலை, நேரம், தேதி சொல்ல முடியும். பாட்டு போடு என்று சொல்லுங்கள்!",
        'time': "இப்போது நேரம் {time}.",
        'date': "இன்றைய தேதி {date}.",
        'play_song': "யூடியூப்பில் {query} பாடலை தேடுகிறேன்.",
        'default': "நான் புரிந்து கொண்டேன். நான் உங்களுக்கு எப்படி உதவ முடியும்?"
    }
    
    @classmethod
    def detect_command(cls, text):
        """Detect command type from text (supports Tamil script and romanized)"""
        text_lower = text.lower()
        
        for command_type, patterns in cls.TAMIL_COMMANDS.items():
            for pattern in patterns:
                if pattern in text or pattern in text_lower:
                    return command_type, pattern
        
        return None, None
    
    @classmethod
    def is_tamil(cls, text):
        """Check if text contains Tamil characters or Tamil romanized words"""
        # Check for Tamil Unicode range (0B80-0BFF)
        for char in text:
            if '\u0B80' <= char <= '\u0BFF':
                return True
        
        # Check for romanized Tamil keywords
        text_lower = text.lower()
        tamil_romanized = ['vanakkam', 'nandri', 'enna', 'eppadi', 'podu', 
                          'thira', 'neram', 'mani', 'paatu', 'paadal']
        return any(word in text_lower for word in tamil_romanized)
    
    @classmethod
    def get_response(cls, command_type, **kwargs):
        """Get Tamil response for a command type"""
        response = cls.TAMIL_RESPONSES.get(command_type, cls.TAMIL_RESPONSES['default'])
        return response.format(**kwargs) if kwargs else response
    
    @classmethod
    def extract_song_query(cls, text):
        """Extract song name from Tamil play command"""
        text_lower = text.lower()
        query = text
        
        # Remove command patterns
        for pattern in cls.TAMIL_COMMANDS.get('play_song', []):
            query = query.replace(pattern, '').strip()
            query = text_lower.replace(pattern.lower(), '').strip()
        
        return query if query else "tamil songs"
