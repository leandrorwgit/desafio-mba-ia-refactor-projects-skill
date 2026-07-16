let nextId = 1;
const orders = [];

function createOrder({ userId, total, items }) {
  const order = { id: nextId++, userId, total, items, status: 'created' };
  orders.push(order);
  return order;
}

function listOrders() {
  return orders;
}

module.exports = { createOrder, listOrders };
