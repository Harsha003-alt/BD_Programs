const express = require('express');

const app = express();
app.use(express.json());

let products = [];

let nextId = 1;

app.get('/products', (req, res) => {
    res.json(products);
});

app.post('/products', (req, res) => {
    const product = {
        id: nextId++,
        name: req.body.name,
        price: req.body.price
    };

    products.push(product);

    res.status(201).json(product);
});

app.listen(4000, () => {
    console.log('Server running on Port 4000');
});