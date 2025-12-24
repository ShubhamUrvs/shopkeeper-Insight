document.addEventListener('DOMContentLoaded', () => {
    fetch('/api/sales')
        .then(response => response.json())
        .then(sales => {
            const tableBody = document.querySelector('#sales-table tbody');
            sales.forEach(sale => {
                const row = document.createElement('tr');
                const items = sale.items.map(item => `${item.name} x ${item.quantity}`).join(', ');
                row.innerHTML = `
                    <td>${new Date(sale.date).toLocaleString()}</td>
                    <td>${items}</td>
                    <td>${sale.total.toFixed(2)}</td>
                `;
                tableBody.appendChild(row);
            });
        })
        .catch(error => console.error('Error fetching sales:', error));
});
