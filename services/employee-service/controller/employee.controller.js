import * as EmployeeModel from '../model/employee.model.js';
import { calculateNetSalary } from '../../../shared/utils/salary.util.js';

const { deduction, net } = calculateNetSalary(employee.salary, employee.country);


export const createEmployee = async (req, res) => {
    const employee = await EmployeeModel.createEmployee(req.body);

    res.status(201).json({
        id: employee.id,
        message: 'Employee created successfully',
    });
};

export const listEmployees = async (req, res) => {
    const employees = await EmployeeModel.getAllEmployees();
    res.status(200).json(employees);
};


export const getEmployee = async (req, res) => {
    const employee = await EmployeeModel.getEmployeeById(req.params.id);

    if (!employee) {
        return res.status(404).json({ message: 'Employee not found' });
    }

    res.status(200).json(employee);
};

export const updateEmployee = async (req, res) => {
    await EmployeeModel.updateEmployee(req.params.id, req.body);
    res.status(200).json({ message: 'Employee updated' });
};


export const deleteEmployee = async (req, res) => {
    await EmployeeModel.deleteEmployee(req.params.id);
    res.status(204).send();
};

export const calculateSalary = async (req, res) => {
    const employee = await EmployeeModel.getEmployeeById(req.params.id);

    if (!employee) {
        return res.status(404).json({ message: 'Employee not found' });
    }

    let deductionRate = 0;

    if (employee.country === 'India') deductionRate = 0.1;
    else if (employee.country === 'United States') deductionRate = 0.12;

    const deduction = employee.salary * deductionRate;
    const net = employee.salary - deduction;

    res.status(200).json({
        employeeId: employee.id,
        country: employee.country,
        gross: employee.salary,
        deduction,
        net,
    });
};



