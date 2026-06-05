document.getElementById('predictionForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const formData = new FormData(e.target);
    const data = {
        day_of_week: formData.get('day_of_week'),
        time_of_day: formData.get('time_of_day'),
        weather: formData.get('weather'),
        road_condition: formData.get('road_condition'),
        road_feature: formData.get('road_feature'),
        vehicle_type_1: formData.get('vehicle_type_1'),
        vehicle_type_2: formData.get('vehicle_type_2'),
        causes: formData.get('causes')
    };
    
    const resultsSection = document.getElementById('resultsSection');
    const resultContainer = document.getElementById('predictionResult');
    
    // Show loading
    resultsSection.style.display = 'block';
    resultContainer.innerHTML = '<div class="spinner"></div><p class="text-center mt-3">Analyzing accident factors...</p>';
    
    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        
        if (result.success) {
            const severity = result.prediction;
            const confidence = result.confidence;
            const probabilities = result.all_probabilities;
            
            let severityClass = 'severity-minor';
            let severityIcon = 'fa-check-circle';
            let severityColor = '#10b981';
            
            if (severity === 'Major') {
                severityClass = 'severity-major';
                severityIcon = 'fa-exclamation-triangle';
                severityColor = '#f59e0b';
            } else if (severity === 'Fatal') {
                severityClass = 'severity-fatal';
                severityIcon = 'fa-skull-crossbones';
                severityColor = '#ef4444';
            }
            
            let probabilityBars = '';
            for (const [sev, prob] of Object.entries(probabilities)) {
                let barColor = '#10b981';
                if (sev === 'Major') barColor = '#f59e0b';
                if (sev === 'Fatal') barColor = '#ef4444';
                
                probabilityBars += `
                    <div class="mb-3">
                        <div class="d-flex justify-content-between mb-1">
                            <span>${sev}</span>
                            <span>${prob}%</span>
                        </div>
                        <div class="progress" style="height: 25px; background: rgba(255,255,255,0.1);">
                            <div class="progress-bar" role="progressbar" 
                                 style="width: ${prob}%; background: ${barColor};" 
                                 aria-valuenow="${prob}" aria-valuemin="0" aria-valuemax="100">
                            </div>
                        </div>
                    </div>
                `;
            }
            
            resultContainer.innerHTML = `
                <div class="severity-card ${severityClass}">
                    <i class="fas ${severityIcon} fa-4x mb-3"></i>
                    <h2>${severity} Accident</h2>
                    <p class="mb-3">The predicted severity of this accident scenario is <strong>${severity}</strong></p>
                    <div class="confidence-badge">
                        <i class="fas fa-chart-line me-2"></i>Confidence: ${confidence}%
                    </div>
                </div>
                
                <div class="mt-4 p-4" style="background: rgba(255,255,255,0.05); border-radius: 15px;">
                    <h5 class="mb-3"><i class="fas fa-percent me-2"></i>Probability Distribution</h5>
                    ${probabilityBars}
                </div>
                
                <div class="text-center mt-4">
                    <button class="btn btn-outline-light" onclick="location.reload()">
                        <i class="fas fa-redo me-2"></i>Make Another Prediction
                    </button>
                </div>
            `;
            
            // Scroll to results
            resultsSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        } else {
            resultContainer.innerHTML = `
                <div class="alert alert-danger">
                    <i class="fas fa-exclamation-circle me-2"></i>
                    Error: ${result.error}
                </div>
            `;
        }
    } catch (error) {
        resultContainer.innerHTML = `
            <div class="alert alert-danger">
                <i class="fas fa-exclamation-circle me-2"></i>
                Error making prediction. Please try again.
            </div>
        `;
        console.error('Prediction error:', error);
    }
});
