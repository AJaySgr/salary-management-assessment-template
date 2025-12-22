import * as EmployeeModel from '../model/employee.model.js';

export const createEmployee = async (req, res) => {
    const employee = await EmployeeModel.createEmployee(req.body);

    res.status(201).json({
        id: employee.id,
        message: 'Employee created successfully',
    });
};

export const getEmployees = async (req, res) => {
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

it('should delete employee', async () => {
    const res = await request(app).delete('/employees/1');
    expect(res.statusCode).toBe(204);
});

export const deleteEmployee = async (req, res) => {
    await EmployeeModel.deleteEmployee(req.params.id);
    res.status(204).send();
};


