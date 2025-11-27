import json
import joblib
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    classification_report, confusion_matrix
)
from imblearn.under_sampling import RandomUnderSampler
from preprocessing.pipeline import PreprocessingPipeline
from config import (
    DECISION_TREE_MODEL, SVM_MODEL, TFIDF_VECTORIZER, PERFORMANCE_METRICS
)

class ModelTrainer:
    def __init__(self):
        self.preprocessor = PreprocessingPipeline()
        self.vectorizer = TfidfVectorizer(max_features=1000)
        self.dt_model = None
        self.svm_model = None
        self.metrics = {}
    
    def prepare_data(self, df, text_col, label_col):
        """Siapkan data untuk training"""
        print("[INFO] Preprocessing text...")
        df['processed_text'] = df[text_col].apply(self.preprocessor.process)
        
        # Filter empty texts
        df = df[df['processed_text'].str.strip().str.len() > 0]
        
        print(f"[INFO] Total samples: {len(df)}")
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            df['processed_text'],
            df[label_col],
            test_size=0.2,
            stratify=df[label_col],
            random_state=42
        )
        
        # Vectorize
        print("[INFO] Vectorizing text with TF-IDF...")
        X_train_vec = self.vectorizer.fit_transform(X_train)
        X_test_vec = self.vectorizer.transform(X_test)
        
        # Handle class imbalance
        print("[INFO] Applying RUS (Random Under Sampler)...")
        rus = RandomUnderSampler(random_state=42)
        X_train_balanced, y_train_balanced = rus.fit_resample(X_train_vec, y_train)
        
        print(f"[INFO] Class distribution after RUS:")
        for emotion, count in pd.Series(y_train_balanced).value_counts().items():
            print(f"  {emotion}: {count}")
        
        return X_train_balanced, X_test_vec, y_train_balanced, y_test
    
    def train_decision_tree(self, X_train, X_test, y_train, y_test):
        """Train Decision Tree model"""
        print("\n[INFO] Training Decision Tree...")
        
        self.dt_model = DecisionTreeClassifier(
            max_depth=20,
            min_samples_split=10,
            min_samples_leaf=5,
            random_state=42
        )
        
        self.dt_model.fit(X_train, y_train)
        
        # Predict
        y_pred = self.dt_model.predict(X_test)
        
        # Calculate metrics
        metrics = {
            'model': 'Decision Tree',
            'accuracy': accuracy_score(y_test, y_pred),
            'precision_macro': precision_score(y_test, y_pred, average='macro', zero_division=0),
            'recall_macro': recall_score(y_test, y_pred, average='macro', zero_division=0),
            'f1_macro': f1_score(y_test, y_pred, average='macro', zero_division=0),
            'precision_micro': precision_score(y_test, y_pred, average='micro', zero_division=0),
            'recall_micro': recall_score(y_test, y_pred, average='micro', zero_division=0),
            'f1_micro': f1_score(y_test, y_pred, average='micro', zero_division=0),
            'report': classification_report(y_test, y_pred, output_dict=True)
        }
        
        print(f"[INFO] DT Accuracy: {metrics['accuracy']:.4f}")
        print(f"[INFO] DT F1-Score (Macro): {metrics['f1_macro']:.4f}")
        
        return metrics
    
    def train_svm(self, X_train, X_test, y_train, y_test):
        """Train SVM model"""
        print("\n[INFO] Training SVM...")
        
        self.svm_model = SVC(
            kernel='rbf',
            C=1.0,
            gamma='scale',
            probability=True,
            random_state=42
        )
        
        self.svm_model.fit(X_train, y_train)
        
        # Predict
        y_pred = self.svm_model.predict(X_test)
        
        # Calculate metrics
        metrics = {
            'model': 'SVM',
            'accuracy': accuracy_score(y_test, y_pred),
            'precision_macro': precision_score(y_test, y_pred, average='macro', zero_division=0),
            'recall_macro': recall_score(y_test, y_pred, average='macro', zero_division=0),
            'f1_macro': f1_score(y_test, y_pred, average='macro', zero_division=0),
            'precision_micro': precision_score(y_test, y_pred, average='micro', zero_division=0),
            'recall_micro': recall_score(y_test, y_pred, average='micro', zero_division=0),
            'f1_micro': f1_score(y_test, y_pred, average='micro', zero_division=0),
            'report': classification_report(y_test, y_pred, output_dict=True)
        }
        
        print(f"[INFO] SVM Accuracy: {metrics['accuracy']:.4f}")
        print(f"[INFO] SVM F1-Score (Macro): {metrics['f1_macro']:.4f}")
        
        return metrics
    
    def compare_models(self, dt_metrics, svm_metrics):
        """Compare models and select best one"""
        print("\n" + "="*60)
        print("MODEL COMPARISON")
        print("="*60)
        
        print(f"\n{'Metric':<20} {'Decision Tree':<20} {'SVM':<20}")
        print("-"*60)
        
        metrics_to_compare = ['accuracy', 'precision_macro', 'recall_macro', 'f1_macro']
        
        for metric in metrics_to_compare:
            dt_val = dt_metrics[metric]
            svm_val = svm_metrics[metric]
            print(f"{metric:<20} {dt_val:<20.4f} {svm_val:<20.4f}")
        
        # Determine best model (by F1-Macro)
        best_model = 'Decision Tree' if dt_metrics['f1_macro'] >= svm_metrics['f1_macro'] else 'SVM'
        print(f"\n✅ Best Model: {best_model}")
        print("="*60)
        
        return best_model, dt_metrics if best_model == 'Decision Tree' else svm_metrics
    
    def save_models(self, best_model_name, best_metrics):
        """Save models and metrics"""
        print("\n[INFO] Saving models...")
        
        joblib.dump(self.vectorizer, TFIDF_VECTORIZER)
        
        if best_model_name == 'Decision Tree':
            joblib.dump(self.dt_model, DECISION_TREE_MODEL)
        else:
            joblib.dump(self.svm_model, SVM_MODEL)
        
        # Save metrics
        metrics_data = {
            'best_model': best_model_name,
            'metrics': {k: v for k, v in best_metrics.items() if k != 'report'},
            'detailed_report': best_metrics['report']
        }
        
        with open(PERFORMANCE_METRICS, 'w') as f:
            json.dump(metrics_data, f, indent=4)
        
        print(f"[INFO] Models saved successfully!")
