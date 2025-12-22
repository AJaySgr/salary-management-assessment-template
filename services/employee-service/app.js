import express from 'express';
import employeeRouter from './route/employee.route.js'
import { logger } from './shared/logger/index.js';


const app = express();
app.use(express.json());
app.use(logger);
app.use('/employees', employeeRouter);

export default app;
