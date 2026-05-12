document.addEventListener('DOMContentLoaded', function () {

    // =========================
    // BAR CHART
    // =========================
    const barCanvas = document.getElementById('financeChart');
    if (barCanvas) {

        const income = parseFloat(barCanvas.dataset.income) || 0;
        const expense = parseFloat(barCanvas.dataset.expense) || 0;

        new Chart(barCanvas, {
            type: 'bar',
            data: {
                labels: ['Income', 'Expenses'],
                datasets: [{
                    label: 'Amount (₹)',
                    data: [income, expense],
                    backgroundColor: ['#22c55e', '#ef4444'],
                    borderRadius: 8
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { display: false }
                },
                scales: {
                    y: {
                        beginAtZero: true
                    }
                }
            }
        });
    }

    // =========================
    // PIE CHART
    // =========================
    const pieCanvas = document.getElementById('categoryPieChart');
    if (pieCanvas) {

        const labelsElement = document.getElementById('category-labels');
        const valuesElement = document.getElementById('category-values');

        const labels = labelsElement
            ? JSON.parse(labelsElement.textContent)
            : [];

        const values = valuesElement
            ? JSON.parse(valuesElement.textContent)
            : [];

        if (labels.length > 0 && values.length > 0) {

            new Chart(pieCanvas, {
                type: 'pie',
                data: {
                    labels: labels,
                    datasets: [{
                        data: values,
                        backgroundColor: [
                            '#3b82f6',
                            '#22c55e',
                            '#f59e0b',
                            '#ef4444',
                            '#8b5cf6',
                            '#06b6d4'
                        ]
                    }]
                },
                options: {
                    responsive: true
                }
            });

        } else {
            console.log("Pie chart has no data.");
        }
    }

});