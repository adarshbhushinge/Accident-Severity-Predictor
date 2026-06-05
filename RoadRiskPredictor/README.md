# 🚗 Road Accident Severity Prediction System

An AI-powered web application that predicts road accident severity using machine learning.

## ✨ Features

- **Landing Page**: Modern dark theme with "Predict. Prevent. Protect." tagline
- **AI Prediction**: Real-time accident severity prediction (Minor/Major/Fatal)
- **Interactive Dashboard**: Visual insights with charts and statistics
- **Color-Coded Results**: 
  - 🟢 Green for Minor accidents
  - 🟠 Orange for Major accidents
  - 🔴 Red for Fatal accidents
- **Mobile Responsive**: Works perfectly on all devices

## 🎯 Model Performance

- **Accuracy**: 62.38%
- **Algorithm**: Random Forest Classifier
- **Dataset**: 8,116 accident records
- **Features**: Weather, road conditions, vehicle types, time, and more

## 🚀 Quick Start

1. **Train the Model** (already done):
   ```bash
   python train_model.py
   ```

2. **Run the Application**:
   ```bash
   python app.py
   ```

3. **Access the App**:
   - Open your browser and visit the application
   - Click "Try Prediction" to make predictions
   - Click "View Insights" to see analytics

## 📊 How to Use

1. **Make a Prediction**:
   - Select day of week, time, weather conditions
   - Choose road surface, vehicle type, and other factors
   - Click "Predict Severity" to get instant results

2. **View Insights**:
   - See model accuracy and performance metrics
   - Analyze severity distribution charts
   - Review top contributing factors

## 🎨 Design Features

- **Dark Theme** with neon highlights (red, yellow, cyan)
- **Smooth Animations** and hover effects
- **Responsive Cards** with gradient backgrounds
- **Interactive Charts** using Chart.js

## 📁 Project Structure

```
├── app.py                      # Flask backend server
├── train_model.py              # ML model training script
├── templates/                  # HTML templates
│   ├── index.html             # Landing page
│   ├── predict.html           # Prediction form
│   └── insights.html          # Analytics dashboard
├── static/
│   ├── css/style.css          # Dark theme styling
│   ├── js/
│   │   ├── predict.js         # Prediction logic
│   │   └── insights.js        # Charts & visualizations
│   └── images/                # Generated charts
├── model.pkl                   # Trained ML model
└── attached_assets/           # Dataset folder
    └── ETP_4_New_Data_Accidents.csv
```

## 🔄 Retraining the Model

To retrain with new data:

1. Replace or update the CSV file in `attached_assets/`
2. Run: `python train_model.py`
3. Restart the Flask server

## 🛠️ Technologies Used

- **Backend**: Flask, Python 3.11
- **ML**: scikit-learn, Random Forest, pandas, numpy
- **Frontend**: HTML5, CSS3, Bootstrap 5, Chart.js
- **Visualization**: Matplotlib, Seaborn

## 📈 Future Enhancements

- XGBoost model implementation
- Additional features (driver age, speed limits)
- Location-based prediction with maps
- Historical trend analysis
- PDF report generation

---

**Status**: ✅ Fully Functional | **Ready for Deployment**
