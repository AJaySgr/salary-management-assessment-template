import { Router } from 'express';
import { calculateSalary, createEmployee, deleteEmployee, updateEmployee, getCountryMetrics, getEmployee, getJobMetrics, listEmployees } from '../controller/employee.controller.js';
import { employeeSchema } from '../config/employee.schema.js';
import { validate } from '../../../shared/middlewares/validate.middleware.js';


const router = Router();

router.post('/', validate(employeeSchema), createEmployee);

router.get('/', listEmployees);

router.get('/:id/salary', calculateSalary);

router.get('/metrics/country/:country', getCountryMetrics);
router.get('/metrics/job/:job', getJobMetrics);

router.get('/:id', getEmployee);
router.put('/:id', updateEmployee);
router.delete('/:id', deleteEmployee);


export default router;