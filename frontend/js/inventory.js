document.addEventListener('DOMContentLoaded', () => {
    const addForm = document.getElementById('add-product-form');
    addForm.addEventListener('submit', (event) => {
        event.preventDefault();
        const formData = new FormData(addForm);
        const productData = Object.fromEntries(formData.entries());
        
        fetch('/api/products', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(productData),
        })
        .then(response => response.json())
        .then(data => {
            console.log('Product added:', data);
            alert('Product added successfully!');
            addForm.reset();
        })
        .catch(error => {
            console.error('Error adding product:', error);
            alert('Error adding product.');
        });
    });

    const updateForm = document.getElementById('update-product-form');
    updateForm.addEventListener('submit', (event) => {
        event.preventDefault();
        const formData = new FormData(updateForm);
        const productData = Object.fromEntries(formData.entries());
        const productId = productData.id;

        fetch(`/api/products/${productId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(productData),
        })
        .then(response => response.json())
        .then(data => {
            console.log('Product updated:', data);
            alert('Product updated successfully!');
            updateForm.reset();
        })
        .catch(error => {
            console.error('Error updating product:', error);
            alert('Error updating product.');
        });
    });

    const deleteForm = document.getElementById('delete-product-form');
    deleteForm.addEventListener('submit', (event) => {
        event.preventDefault();
        const formData = new FormData(deleteForm);
        const productData = Object.fromEntries(formData.entries());
        const productId = productData.id;

        fetch(`/api/products/${productId}`, {
            method: 'DELETE',
        })
        .then(response => {
            if (response.status === 204) {
                console.log('Product deleted');
                alert('Product deleted successfully!');
                deleteForm.reset();
            } else {
                alert('Error deleting product.');
            }
        })
        .catch(error => {
            console.error('Error deleting product:', error);
            alert('Error deleting product.');
        });
    });
});
