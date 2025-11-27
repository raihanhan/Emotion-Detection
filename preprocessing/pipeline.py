import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

from .text_cleaner import TextCleaner
from .contractions import ContractionExpander
from .lemmatizer import TextLemmatizer

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

class PreprocessingPipeline:
    def __init__(self):
        self.cleaner = TextCleaner()
        self.expander = ContractionExpander()
        self.lemmatizer = TextLemmatizer()
        
        # Stopwords dengan preservasi negation words
        self.stopwords = set(stopwords.words('english'))
        self.negation_words = {'ain', 'cannot', 'cant', 'doesnt', 'dont', 
                               'never', 'no', 'not', 'wont', 'wouldnt'}
        self.stopwords = self.stopwords - self.negation_words
    
    def process(self, text):
        """Jalankan full preprocessing pipeline"""
        # 1. Clean text
        text = self.cleaner.clean(text)
        
        # 2. Check if English
        if not self.cleaner.is_english(text):
            return ""
        
        # 3. Expand contractions
        text = self.expander.expand(text)
        
        # 4. Remove stopwords (keep negations)
        tokens = text.split()
        tokens = [word for word in tokens if word not in self.stopwords]
        text = ' '.join(tokens)
        
        # 5. Tokenize
        tokens = word_tokenize(text)
        
        # 6. Lemmatize
        tokens = self.lemmatizer.lemmatize(tokens)
        
        return ' '.join(tokens)
