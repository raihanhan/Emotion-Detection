import nltk
from nltk.stem import WordNetLemmatizer

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')

class TextLemmatizer:
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()
    
    def lemmatize(self, tokens):
        """Lemmatize list of tokens"""
        if not isinstance(tokens, list):
            tokens = tokens.split()
        
        return [self.lemmatizer.lemmatize(word) for word in tokens]
