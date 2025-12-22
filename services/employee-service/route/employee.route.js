import { Router } from 'express';
import { createEmployee, getEmployee, listEmployees } from '../controller/employee.controller.js';
import { employeeSchema } from '../config/employee.schema.js';
import { validate } from '../../../shared/middlewares/validate.middleware.js';

const router = Router();

router.post('/', validate(employeeSchema), createEmployee);
router.get('/list', listEmployees);
router.get('/:id', getEmployee);



export default router;
