from models.model_trainer import ModelTrainer
import pandas as pd

# Load your training data
df = pd.read_csv('data/your_training_data.csv')

trainer = ModelTrainer()
X_train, X_test, y_train, y_test = trainer.prepare_data(
    df, 
    text_col='message',
    label_col='emotion'
)

# Train both models
dt_metrics = trainer.train_decision_tree(X_train, X_test, y_train, y_test)
svm_metrics = trainer.train_svm(X_train, X_test, y_train, y_test)

# Compare and save
best_model, best_metrics = trainer.compare_models(dt_metrics, svm_metrics)
trainer.save_models(best_model, best_metrics)
