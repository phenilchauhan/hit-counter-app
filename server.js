const express = require('express');
const cors = require('cors');
const path = require('path');

const app = express();
app.use(cors());
app.use(express.json());
app.use(express.static(__dirname)); // Serve index.html

let requestCount = 0;

// POST endpoint to update count
app.post('/update', (req, res) => {
    requestCount++;
    res.json({ success: true, count: requestCount });
});

// GET endpoint to return count
app.get('/count', (req, res) => {
    res.json({ count: requestCount });
});

const PORT = 5000;
app.listen(PORT, () => {
    console.log(`Server running at http://localhost:${PORT}`);
});
