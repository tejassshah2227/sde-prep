// Fetch products from backend and show
async function loadProducts() {
    const response = await fetch('/api/products');
    const products = await response.json();

    const list = document.getElementById('product-list');
    products.forEach(product => {
        const item = document.createElement('li');
        item.textContent = `${product.name} - $${product.price}`;
        list.appendChild(item);
    });
}

// Send order to backend
async function placeOrder() {
    const name = document.getElementById('customerName').value;
    if (!name) {
        alert('Please enter your name.');
        return;
    }

    const order = {
        customerName: name,
        items: [{ id: 1, quantity: 2 }] // Hardcoded example
    };

    const response = await fetch('/api/order', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(order)
    });

    const result = await response.json();
    alert(result.message);
}

// Load products when page loads
loadProducts();
