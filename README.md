# Inventory Management and Billing System

This is a simple web-based Inventory Management and Billing System designed for small-scale shopkeepers. It's built with Python for the backend and HTML, CSS, and JavaScript for the frontend, with no external libraries or frameworks.

## Features

-   **Homepage:** A central navigation hub.
-   **Product Listing:** View all available products.
-   **Inventory Management:** Add, update, and delete products.
-   **Billing:** Create bills and generate invoices.
-   **Sales Summary:** View a summary of all sales.

## Project Structure

```
inventory_billing_system/
├── backend/
│   ├── data/
│   │   ├── products.json
│   │   └── sales.json
│   └── server.py
├── frontend/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   ├── billing.js
│   │   ├── inventory.js
│   │   ├── products.js
│   │   └── sales.js
│   ├── billing.html
│   ├── index.html
│   ├── inventory.html
│   ├── products.html
│   └── sales.html
└── README.md
```

## How to Run the Project

1.  **Navigate to the backend directory:**

    ```bash
    cd inventory_billing_system/backend
    ```

2.  **Start the Python server:**

    ```bash
    python server.py
    ```

3.  **Open your web browser:**

    Navigate to the following URL:

    ```
    http://localhost:8000
    ```

    You should see the homepage of the application. From there, you can navigate to the different pages of the system.

## Technology Stack

-   **Frontend:** HTML, CSS, JavaScript
-   **Backend:** Python 3 (with built-in `http.server`)
-   **Data Storage:** JSON files
-   **Development Environment:** VS Code
