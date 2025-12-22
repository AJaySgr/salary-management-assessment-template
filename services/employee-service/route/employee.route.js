import { Router } from 'express';
import { calculateSalary, createEmployee, getCountryMetrics, getEmployee, getJobMetrics, listEmployees } from '../controller/employee.controller.js';
import { employeeSchema } from '../config/employee.schema.js';
import { validate } from '../../../shared/middlewares/validate.middleware.js';

const router = Router();

router.post('/', validate(employeeSchema), createEmployee);
router.get('/list', listEmployees);
router.get('/:id', getEmployee);
router.get('/:id/salary', calculateSalary);
router.get('/metrics/country/:country', getCountryMetrics);
router.get('/metrics/job/:job', getJobMetrics);

export default router;