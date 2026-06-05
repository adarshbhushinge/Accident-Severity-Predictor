import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
import json
import warnings
warnings.filterwarnings('ignore')

def train_accident_model(csv_path='attached_assets/ETP_4_New_Data_Accidents.csv'):
    """Train accident severity prediction model"""
    
    print("Loading dataset...")
    df = pd.read_csv(csv_path)
    
    print(f"Dataset shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
    
    # Drop columns that won't be used for prediction
    df = df.drop(['Date', 'Accident_Location_A', 'Accident_Location_A_Chainage_km', 
                  'Accident_Location_A_Chainage_km_RoadSide'], axis=1)
    
    # Handle missing values
    print("Handling missing values...")
    df = df.fillna(df.median(numeric_only=True))
    
    # For categorical columns, fill with mode
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].fillna(df[col].mode()[0] if not df[col].mode().empty else 'Unknown')
    
    # Target variable
    target_col = 'Accident_Severity_C'
    
    # Separate features and target
    X = df.drop(target_col, axis=1)
    y = df[target_col]
    
    # Map severity to labels: 1=Minor, 2=Minor, 3=Major, 4=Fatal
    severity_mapping = {1: 'Minor', 2: 'Minor', 3: 'Major', 4: 'Fatal'}
    y = y.map(severity_mapping)
    
    # Encode categorical features
    label_encoders = {}
    for col in X.columns:
        if X[col].dtype == 'object' or col == 'Day_of_Week':
            le = LabelEncoder()
            X[col] = le.fit_transform(X[col].astype(str))
            label_encoders[col] = le
    
    # Split data
    print("Splitting data (80/20)...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    # Train Random Forest model
    print("Training Random Forest model...")
    model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10, n_jobs=-1)
    model.fit(X_train, y_train)
    
    # Predictions
    y_pred = model.predict(X_test)
    
    # Calculate accuracy
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Model Accuracy: {accuracy * 100:.2f}%")
    
    # Confusion Matrix
    cm = confusion_matrix(y_test, y_pred, labels=['Minor', 'Major', 'Fatal'])
    
    # Save confusion matrix plot
    plt.figure(figsize=(10, 8))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=['Minor', 'Major', 'Fatal'],
                yticklabels=['Minor', 'Major', 'Fatal'])
    plt.title('Confusion Matrix', fontsize=16, fontweight='bold')
    plt.ylabel('True Label', fontsize=12)
    plt.xlabel('Predicted Label', fontsize=12)
    plt.tight_layout()
    plt.savefig('static/images/confusion_matrix.png', dpi=100, bbox_inches='tight')
    print("Confusion matrix saved to static/images/confusion_matrix.png")
    
    # Feature importance
    feature_importance = pd.DataFrame({
        'feature': X.columns,
        'importance': model.feature_importances_
    }).sort_values('importance', ascending=False).head(10)
    
    # Save feature importance plot
    plt.figure(figsize=(12, 6))
    plt.barh(feature_importance['feature'], feature_importance['importance'], color='#00d9ff')
    plt.xlabel('Importance Score', fontsize=12)
    plt.ylabel('Features', fontsize=12)
    plt.title('Top 10 Feature Importance', fontsize=16, fontweight='bold')
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig('static/images/feature_importance.png', dpi=100, bbox_inches='tight')
    print("Feature importance saved to static/images/feature_importance.png")
    
    # Save model and encoders
    model_data = {
        'model': model,
        'label_encoders': label_encoders,
        'feature_names': X.columns.tolist(),
        'accuracy': accuracy,
        'severity_classes': ['Minor', 'Major', 'Fatal']
    }
    
    joblib.dump(model_data, 'model.pkl')
    print("Model saved as model.pkl")
    
    # Save severity distribution data
    severity_dist = y.value_counts().to_dict()
    
    # Save insights data
    insights_data = {
        'severity_distribution': severity_dist,
        'total_accidents': len(y),
        'accuracy': float(accuracy),
        'feature_importance': feature_importance.to_dict('records')
    }
    
    with open('static/insights_data.json', 'w') as f:
        json.dump(insights_data, f)
    print("Insights data saved to static/insights_data.json")
    
    print("\n" + "="*50)
    print("MODEL TRAINING COMPLETE!")
    print("="*50)
    print(f"Accuracy: {accuracy * 100:.2f}%")
    print(f"Total samples: {len(y)}")
    print(f"Training samples: {len(y_train)}")
    print(f"Test samples: {len(y_test)}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    return model_data

if __name__ == "__main__":
    train_accident_model()
