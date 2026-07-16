const request = require('supertest');
const { createApp } = require('../src/app');

test('health responds', async () => {
  const response = await request(createApp()).get('/health');
  expect(response.status).toBe(200);
  expect(response.body).toEqual({ status: 'ok' });
});

test('courses respond', async () => {
  const response = await request(createApp()).get('/courses');
  expect(response.status).toBe(200);
  expect(Array.isArray(response.body)).toBe(true);
});
