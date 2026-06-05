// Severity Distribution Chart
const severityCtx = document.getElementById('severityChart');
if (severityCtx) {
    const severityData = insightsData.severity_distribution || {};
    
    new Chart(severityCtx, {
        type: 'doughnut',
        data: {
            labels: Object.keys(severityData),
            datasets: [{
                label: 'Accidents',
                data: Object.values(severityData),
                backgroundColor: [
                    'rgba(16, 185, 129, 0.8)',
                    'rgba(245, 158, 11, 0.8)',
                    'rgba(239, 68, 68, 0.8)'
                ],
                borderColor: [
                    'rgba(16, 185, 129, 1)',
                    'rgba(245, 158, 11, 1)',
                    'rgba(239, 68, 68, 1)'
                ],
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        color: '#ffffff',
                        font: {
                            size: 14
                        },
                        padding: 20
                    }
                },
                title: {
                    display: false
                }
            }
        }
    });
}

// Top Contributing Factors Chart
const factorsCtx = document.getElementById('factorsChart');
if (factorsCtx) {
    const featureImportance = insightsData.feature_importance || [];
    const topFeatures = featureImportance.slice(0, 8);
    
    const labels = topFeatures.map(item => item.feature || 'Unknown');
    const values = topFeatures.map(item => (item.importance * 100).toFixed(2));
    
    new Chart(factorsCtx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: 'Importance Score (%)',
                data: values,
                backgroundColor: 'rgba(0, 217, 255, 0.7)',
                borderColor: 'rgba(0, 217, 255, 1)',
                borderWidth: 2,
                borderRadius: 8
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            indexAxis: 'y',
            plugins: {
                legend: {
                    display: false
                },
                title: {
                    display: false
                }
            },
            scales: {
                x: {
                    beginAtZero: true,
                    grid: {
                        color: 'rgba(255, 255, 255, 0.1)'
                    },
                    ticks: {
                        color: '#ffffff'
                    }
                },
                y: {
                    grid: {
                        color: 'rgba(255, 255, 255, 0.1)'
                    },
                    ticks: {
                        color: '#ffffff'
                    }
                }
            }
        }
    });
}
