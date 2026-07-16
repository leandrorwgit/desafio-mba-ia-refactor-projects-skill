const express = require('express');
const settings = require('./config/settings');
const routes = require('./routes');
const errorHandler = require('./middlewares/errorHandler');

function createApp() {
  const app = express();
  app.use(express.json());
  app.use(routes);
  app.use(errorHandler);
  return app;
}

const app = createApp();

if (require.main === module) {
  app.listen(settings.port, () => console.log(`API listening on ${settings.port}`));
}

module.exports = { app, createApp };
