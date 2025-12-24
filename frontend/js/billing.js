document.addEventListener('DOMContentLoaded', () => {
    const productSearch = document.getElementById('product-search');
    const billingQuantity = document.getElementById('billing-quantity');
    const addToCartBtn = document.getElementById('add-to-cart');
    const cartTableBody = document.querySelector('#cart-table tbody');
    const totalAmountSpan = document.getElementById('total-amount');
    const generateInvoiceBtn = document.getElementById('generate-invoice');
    const invoiceModal = document.getElementById('invoice-modal');
    const invoiceDetails = document.getElementById('invoice-details');
    const closeButton = document.querySelector('.close-button');

    let products = [];
    let cart = [];

    // Fetch products for the dropdown
    fetch('/api/products')
        .then(response => response.json())
        .then(data => {
            products = data;
            products.forEach(product => {
                const option = document.createElement('option');
                option.value = product.id;
                option.textContent = `${product.name} - $${product.price}`;
                productSearch.appendChild(option);
            });
        });

    addToCartBtn.addEventListener('click', () => {
        const productId = parseInt(productSearch.value);
        const quantity = parseInt(billingQuantity.value);
        const product = products.find(p => p.id === productId);

        if (product && quantity > 0) {
            const cartItem = cart.find(item => item.id === productId);
            if (cartItem) {
                cartItem.quantity += quantity;
            } else {
                cart.push({ ...product, quantity });
            }
            renderCart();
        }
    });

    function renderCart() {
        cartTableBody.innerHTML = '';
        let totalAmount = 0;
        cart.forEach(item => {
            const row = document.createElement('tr');
            const itemTotal = item.price * item.quantity;
            totalAmount += itemTotal;
            row.innerHTML = `
                <td>${item.id}</td>
                <td>${item.name}</td>
                <td>${item.price.toFixed(2)}</td>
                <td>${item.quantity}</td>
                <td>${itemTotal.toFixed(2)}</td>
            `;
            cartTableBody.appendChild(row);
        });
        totalAmountSpan.textContent = totalAmount.toFixed(2);
    }

    generateInvoiceBtn.addEventListener('click', () => {
        if (cart.length === 0) {
            alert('Cart is empty!');
            return;
        }

        const bill = {
            date: new Date().toISOString(),
            items: cart,
            total: parseFloat(totalAmountSpan.textContent)
        };

        fetch('/api/billing', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(bill)
        })
        .then(response => response.json())
        .then(data => {
            alert('Invoice generated successfully!');
            displayInvoice(bill);
            cart = [];
            renderCart();
        })
        .catch(error => {
            console.error('Error generating invoice:', error);
            alert('Error generating invoice.');
        });
    });

    function displayInvoice(bill) {
        invoiceDetails.innerHTML = `
            <p><strong>Date:</strong> ${new Date(bill.date).toLocaleString()}</p>
            <h3>Items:</h3>
            <ul>
                ${bill.items.map(item => `<li>${item.name} x ${item.quantity} - $${(item.price * item.quantity).toFixed(2)}</li>`).join('')}
            </ul>
            <h3>Total: $${bill.total.toFixed(2)}</h3>
        `;
        invoiceModal.style.display = 'block';
    }

    closeButton.addEventListener('click', () => {
        invoiceModal.style.display = 'none';
    });

    window.addEventListener('click', (event) => {
        if (event.target === invoiceModal) {
            invoiceModal.style.display = 'none';
        }
    });
});
