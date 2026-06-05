# Road Accident Severity Prediction System

## Overview

This is an AI-powered web application that predicts the severity of road accidents using machine learning. The system analyzes various factors including time, weather conditions, road features, and vehicle types to classify accidents as Minor, Major, or Fatal. Built with Flask for the backend and a Random Forest classifier for predictions, it provides both real-time predictions and analytical insights through an interactive dashboard.

**Status**: ✅ Fully Functional (October 14, 2025)
**Model Accuracy**: 62.38%
**Total Accidents Analyzed**: 8,116

## Recent Changes (October 14, 2025)

- ✅ Implemented complete Flask web application with dark theme and neon highlights
- ✅ Trained Random Forest model on 8,116 accident records (62.38% accuracy)
- ✅ Created landing page with "Predict. Prevent. Protect." tagline and gradient overlay
- ✅ Built interactive prediction form with all requested features
- ✅ Implemented color-coded severity results (Green=Minor, Orange=Major, Red=Fatal)
- ✅ Added insights dashboard with Chart.js visualizations
- ✅ Generated confusion matrix and feature importance charts
- ✅ All pages are fully responsive and mobile-friendly

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Technology Stack**: HTML templates with Bootstrap 5 for responsive UI, Chart.js for data visualizations
- **Design Pattern**: Server-side rendering with Jinja2 templates
- **Styling**: Dark theme with neon highlights using CSS custom properties for consistent theming
- **User Interface Components**:
  - Landing page with feature showcase
  - Prediction form with input validation
  - Insights dashboard with interactive charts
- **Client-Side Logic**: Vanilla JavaScript for form handling and API communication

### Backend Architecture
- **Framework**: Flask (Python web framework)
- **Architecture Pattern**: MVC-like structure with routes, templates, and static assets
- **Key Components**:
  - `app.py`: Main application server with route handlers for landing, prediction, and insights pages
  - `train_model.py`: Standalone model training script using scikit-learn
  - Model persistence using joblib for serialization
- **Data Processing Flow**:
  1. User submits prediction form
  2. Flask endpoint receives POST request with accident parameters
  3. Features are encoded using pre-fitted label encoders
  4. Random Forest model generates prediction with confidence scores
  5. Results returned as JSON response

### Machine Learning Pipeline
- **Algorithm**: Random Forest Classifier chosen for handling categorical features and providing feature importance
- **Preprocessing**:
  - Label encoding for categorical variables (weather, road conditions, vehicle types)
  - Missing value imputation using median for numeric, mode for categorical
  - Severity mapping: 1-2 → Minor, 3 → Major, 4 → Fatal
- **Feature Engineering**:
  - Time extraction from timestamp (hour-based features)
  - Categorical encoding for day of week, weather, road conditions, vehicle types, and accident causes
- **Model Artifacts**: Saved as pickle file containing model, encoders, feature names, and accuracy metrics
- **Evaluation**: Accuracy score, confusion matrix, and classification report generated during training

### Data Storage
- **Training Data**: CSV file (`ETP_4_New_Data_Accidents.csv`) containing historical accident records
- **Model Storage**: Serialized pickle file (`model.pkl`) containing trained model and metadata
- **Insights Cache**: JSON file (`insights_data.json`) storing pre-calculated statistics for dashboard
- **Session Management**: Flask session with configurable secret key from environment variables

### Application State Management
- **Model Loading**: Lazy loading pattern - model loaded once at application startup
- **Error Handling**: Graceful degradation when model is unavailable, with user-friendly error messages
- **Configuration**: Environment-based configuration for session secrets and deployment settings

## External Dependencies

### Python Libraries
- **Flask**: Web framework for routing and request handling
- **scikit-learn**: Machine learning library for Random Forest classifier, preprocessing, and metrics
- **pandas**: Data manipulation and CSV processing
- **numpy**: Numerical operations and array handling
- **joblib**: Model serialization and deserialization
- **matplotlib**: Plot generation for model evaluation
- **seaborn**: Statistical data visualization

### Frontend Libraries (CDN)
- **Bootstrap 5.3.0**: CSS framework for responsive design and UI components
- **Font Awesome 6.4.0**: Icon library for visual elements
- **Chart.js**: JavaScript charting library for insights dashboard visualizations

### Development Tools
- **warnings**: Python standard library for suppressing non-critical warnings during model training
- **matplotlib backend**: Configured to use 'Agg' for non-GUI environments

### File System Dependencies
- CSV dataset file must be present at `attached_assets/ETP_4_New_Data_Accidents.csv`
- Model file expected at `model.pkl` in root directory
- Insights data cached at `static/insights_data.json`
- Template files in `templates/` directory
- Static assets (CSS, JS) in `static/` directory