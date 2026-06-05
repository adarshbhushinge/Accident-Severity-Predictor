from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import pandas as pd
import json
import os

app = Flask(__name__)
app.secret_key = os.environ.get('SESSION_SECRET', 'dev-secret-key-123')

# Load model data
try:
    model_data = joblib.load('model.pkl')
    model = model_data['model']
    label_encoders = model_data['label_encoders']
    feature_names = model_data['feature_names']
    accuracy = model_data['accuracy']
    print(f"Model loaded successfully! Accuracy: {accuracy * 100:.2f}%")
except:
    model_data = None
    model = None
    print("Model not found. Please run train_model.py first.")

@app.route('/')
def index():
    """Landing page"""
    return render_template('index.html')

@app.route('/predict-page')
def predict_page():
    """Prediction form page"""
    return render_template('predict.html', model_loaded=model is not None)

@app.route('/predict', methods=['POST'])
def predict():
    """Handle prediction request"""
    if model is None:
        return jsonify({
            'error': 'Model not loaded. Please train the model first.',
            'success': False
        })
    
    try:
        data = request.json
        
        # Extract features from request
        # Time processing
        time_str = data.get('time_of_day', '12:00')
        hour = int(time_str.split(':')[0])
        
        # Create feature dictionary matching training data
        features = {
            'Day_of_Week': int(data.get('day_of_week', 1)),
            'Time_of_Accident': time_str,
            'Causes_D': int(data.get('causes', 2)),
            'Road_Feature_E': int(data.get('road_feature', 2)),
            'Road_Condition_F': int(data.get('road_condition', 1)),
            'Weather_Conditions_H': int(data.get('weather', 8)),
            'Vehicle_Type_Involved_J_V1': int(data.get('vehicle_type_1', 1)),
            'Vehicle_Type_Involved_J_V2': int(data.get('vehicle_type_2', 0))
        }
        
        # Encode features
        encoded_features = []
        for col in feature_names:
            if col in features:
                val = features[col]
                if col in label_encoders:
                    # For encoded features, try to transform or use default
                    try:
                        encoded_val = label_encoders[col].transform([str(val)])[0]
                    except:
                        encoded_val = 0
                    encoded_features.append(encoded_val)
                else:
                    encoded_features.append(val)
            else:
                encoded_features.append(0)
        
        # Make prediction
        X_pred = np.array(encoded_features).reshape(1, -1)
        prediction = model.predict(X_pred)[0]
        probabilities = model.predict_proba(X_pred)[0]
        
        # Get confidence for predicted class
        class_idx = list(model.classes_).index(prediction)
        confidence = float(probabilities[class_idx]) * 100
        
        # Get all probabilities
        prob_dict = {cls: float(prob) * 100 for cls, prob in zip(model.classes_, probabilities)}
        
        return jsonify({
            'success': True,
            'prediction': prediction,
            'confidence': round(confidence, 2),
            'probabilities': prob_dict,
            'all_probabilities': {cls: round(prob, 2) for cls, prob in prob_dict.items()}
        })
        
    except Exception as e:
        return jsonify({
            'error': str(e),
            'success': False
        })

@app.route('/insights')
def insights():
    """Insights dashboard page"""
    # Load insights data
    try:
        with open('static/insights_data.json', 'r') as f:
            insights_data = json.load(f)
    except:
        insights_data = {
            'severity_distribution': {},
            'total_accidents': 0,
            'accuracy': 0
        }
    
    return render_template('insights.html', 
                          model_loaded=model is not None,
                          accuracy=round(accuracy * 100, 2) if model else 0,
                          insights_data=insights_data)

@app.route('/model-info')
def model_info():
    """Get model information"""
    if model is None:
        return jsonify({'loaded': False})
    
    return jsonify({
        'loaded': True,
        'accuracy': round(accuracy * 100, 2),
        'features': feature_names,
        'classes': list(model.classes_)
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
