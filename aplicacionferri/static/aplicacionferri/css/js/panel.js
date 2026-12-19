const grafico_panel = document.getElementById('lineachart')
new Chart(grafico_panel, {
    type: 'line',
    data: {
        labels: ['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio', 'Julio', 'Agosto', 'Septiembre', 'Octubre', 'Noviembre', 'Diciembre'],
        datasets: [{
            label: 'Empresas',
            data: [5, 10, 20, 6, 30, 10, 70, 25, 18, 160, 62, 38],
            borderColor: '#FD8F05',
            backgroundColor: '#FD8F05',
            borderRadius: 12,
        },
        {
            label: 'Usuarios',
            data: [40, 30, 25, 12, 70, 70, 80, 35, 28, 140, 72, 48],
            borderColor: '#0352AD',
            backgroundColor: '#0352AD',
            borderRadius: 12,
        }]
    },
    options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
            x: {
                ticks: {
                    color: '#353E5F'
                }
            }
        }

    }
})