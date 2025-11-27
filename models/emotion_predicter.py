import joblib
import json
from config import DECISION_TREE_MODEL, SVM_MODEL, TFIDF_VECTORIZER, PERFORMANCE_METRICS
from preprocessing.pipeline import PreprocessingPipeline

class EmotionPredictor:
    def __init__(self):
        self.preprocessor = PreprocessingPipeline()
        self.vectorizer = joblib.load(TFIDF_VECTORIZER)
        
        # Load best model
        with open(PERFORMANCE_METRICS, 'r') as f:
            metrics = json.load(f)
        
        best_model_name = metrics['best_model']
        
        if best_model_name == 'Decision Tree':
            self.model = joblib.load(DECISION_TREE_MODEL)
        else:
            self.model = joblib.load(SVM_MODEL)
        
        self.best_model_name = best_model_name
    
    def predict_emotion(self, text):
        """Predict emotion dari text"""
        # Preprocess
        processed_text = self.preprocessor.process(text)
        
        if not processed_text:
            return None, 0.0
        
        # Vectorize
        X = self.vectorizer.transform([processed_text])
        
        # Predict
        emotion = self.model.predict(X)
        
        # Get confidence
        try:
            probabilities = self.model.predict_proba(X)
            confidence = max(probabilities)
        except:
            confidence = 1.0
        
        return emotion, float(confidence)
    
    def get_model_info(self):
        """Get information about loaded model"""
        with open(PERFORMANCE_METRICS, 'r') as f:
            metrics = json.load(f)
        
        return {
            'model_name': metrics['best_model'],
            'accuracy': metrics['metrics']['accuracy'],
            'f1_score': metrics['metrics']['f1_macro']
        }
