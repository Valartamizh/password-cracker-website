const methodUsed = document.body.getAttribute('data-method');
const timeTaken = parseInt(document.body.getAttribute('data-time'));

const labels = ['Dictionary', 'Brute Force', 'Pattern Match'];
const values = [
    methodUsed === 'Dictionary Attack' ? timeTaken : 0,
    methodUsed === 'Brute Force' ? timeTaken : 0,
    0
];

const data = {
    labels: labels,
    datasets: [{
        label: 'Time (ms)',
        data: values,
        backgroundColor: ['#0d6efd', '#dc3545', '#198754'],
        borderRadius: 6,
        hoverBackgroundColor: ['#3399ff', '#ff6666', '#33cc99']
    }]
};

const config = {
    type: 'bar',
    data: data,
    options: {
        animation: {
            duration: 1200,
            easing: 'easeOutBounce'
        },
        plugins: {
            legend: { display: false },
            tooltip: {
                callbacks: {
                    label: ctx => `${ctx.dataset.label}: ${ctx.raw} ms`
                }
            }
        },
        scales: {
            y: {
                beginAtZero: true,
                title: {
                    display: true,
                    text: 'Time (ms)'
                },
                ticks: {
                    stepSize: 200
                }
            }
        }
    }
};

const ctx = document.getElementById('speedChart').getContext('2d');
new Chart(ctx, config);
