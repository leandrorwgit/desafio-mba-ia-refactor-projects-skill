const courses = new Map([
  [1, { id: 1, title: 'Prompt Engineering', price: 199, stock: 20 }],
  [2, { id: 2, title: 'LangChain Foundations', price: 249, stock: 12 }],
]);

function listCourses() {
  return Array.from(courses.values());
}

function getCourse(id) {
  return courses.get(Number(id)) || null;
}

function reserveSeat(id, quantity) {
  const course = getCourse(id);
  if (!course) return false;
  if (course.stock < quantity) throw new Error('Estoque insuficiente');
  course.stock -= quantity;
  return true;
}

module.exports = { listCourses, getCourse, reserveSeat };
