const express = require('express');
const courseController = require('../controllers/courseController');
const checkoutController = require('../controllers/checkoutController');

const router = express.Router();

router.get('/health', (req, res) => res.json({ status: 'ok' }));
router.get('/courses', courseController.listCourses);
router.get('/orders', checkoutController.listOrders);
router.post('/checkout', checkoutController.checkout);

module.exports = router;
