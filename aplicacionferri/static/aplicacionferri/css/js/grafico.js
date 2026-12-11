// Grafico de linea de ventas mensuales
const grafico = document.getElementById('grafico_ventas')
//crear el grafico

new Chart(grafico, {
    type: 'line',
    data: {
        labels: ['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio'],
        datasets: [{
            label: 'ventas',
            data: [100, 120, 80, 200, 150, 600],
            borderColor: '#33659F'
        }]
    },
    options: {
        responsive: true,
        maintainAspectRatio: false // Permite controlar ancho y alto con mayor libertad
    }
})

