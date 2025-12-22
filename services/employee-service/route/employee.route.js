import { Router } from 'express';
import { createEmployee } from '../controller/employee.controller.js';
import { employeeSchema } from '../config/employee.schema.js';
import { validate } from '../../../shared/middlewares/validate.middleware.js';

const router = Router();

router.post('/employees', validate(employeeSchema), createEmployee);

export default router;
