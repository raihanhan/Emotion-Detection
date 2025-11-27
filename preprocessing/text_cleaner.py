import re
import string
from langdetect import detect, DetectorFactory

DetectorFactory.seed = 0

class TextCleaner:
    def __init__(self):
        self.punctuation_to_remove = string.punctuation.replace("'", "")
    
    def clean(self, text):
        """Clean text: lowercase, remove punctuation, URLs"""
        if not isinstance(text, str):
            return ""
        
        # Lowercase
        text = text.lower()
        
        # Remove URLs
        text = re.sub(r'http\S+|www\S+', '', text)
        
        # Remove special punctuation
        text = text.translate(str.maketrans('', '', self.punctuation_to_remove))
        
        # Remove extra spaces
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text
    
    def is_english(self, text):
        """Check if text is English"""
        try:
            return detect(text) == 'en'
        except:
            return False
