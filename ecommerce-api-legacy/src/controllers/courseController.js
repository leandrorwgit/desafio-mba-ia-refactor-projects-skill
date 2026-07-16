const courseModel = require('../models/courseModel');

function listCourses(req, res) {
  res.json(courseModel.listCourses());
}

module.exports = { listCourses };
