const express = require('express');
const app = express();
const PORT = 3000;

// Middleware to parse incoming JSON request bodies
app.use(express.json());

let orders = [];

// Add a new order to the shopping cart
app.post('/add-orders', (req, res) => {
  const { user, product, quantity, price } = req.body;

  if (!user || !product || !quantity || !price) {
    return res.status(400).json({
      message: 'Please provide all order details'
    });
  }

  const order = {
    id: orders.length + 1,
    user,
    product,
    quantity,
    price,
    total: quantity * price,
    date: new Date()
  };

  orders.push(order);

  res.status(201).json({
    message: 'Order added successfully',
    order: order
  });
});

// Show up to 5 most recent orders (newest first)
app.get('/show-orders', (req, res) => {
  const recentOrders = orders.slice(-5).reverse();

  res.json({
    message: 'Recent orders',
    orders: recentOrders
  });
});

// Start the server
app.listen(PORT, () => {
  console.log(`Shopping Cart Server running on port ${PORT}`);
});