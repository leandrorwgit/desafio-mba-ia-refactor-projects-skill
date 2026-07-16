const courseModel = require('../models/courseModel');
const orderModel = require('../models/orderModel');

function parsePositiveInt(value, field) {
  const parsed = Number(value);
  if (!Number.isInteger(parsed) || parsed <= 0) {
    const error = new Error(`${field} deve ser inteiro positivo`);
    error.status = 400;
    throw error;
  }
  return parsed;
}

function checkout(req, res, next) {
  try {
    const userId = parsePositiveInt(req.body.userId, 'userId');
    const items = Array.isArray(req.body.items) ? req.body.items : [];
    if (items.length === 0) {
      const error = new Error('items é obrigatório');
      error.status = 400;
      throw error;
    }

    let total = 0;
    const normalizedItems = items.map((item) => {
      const courseId = parsePositiveInt(item.courseId, 'courseId');
      const quantity = parsePositiveInt(item.quantity, 'quantity');
      const course = courseModel.getCourse(courseId);
      if (!course) {
        const error = new Error('Curso não encontrado');
        error.status = 404;
        throw error;
      }
      total += course.price * quantity;
      return { courseId, quantity };
    });

    normalizedItems.forEach((item) => courseModel.reserveSeat(item.courseId, item.quantity));
    const order = orderModel.createOrder({ userId, total, items: normalizedItems });
    res.status(201).json(order);
  } catch (error) {
    next(error);
  }
}

function listOrders(req, res) {
  res.json(orderModel.listOrders());
}

module.exports = { checkout, listOrders };
