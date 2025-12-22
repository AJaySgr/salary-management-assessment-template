import { Router } from 'express';
import { createEmployee, getEmployee, getEmployees } from '../controller/employee.controller.js';
import { employeeSchema } from '../config/employee.schema.js';
import { validate } from '../../../shared/middlewares/validate.middleware.js';

const router = Router();

router.post('/employees', validate(employeeSchema), createEmployee);
router.get('/', getEmployees);
router.get('/:id', getEmployee);



export default router;
