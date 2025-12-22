import { getDB } from '../config/db.js';

export const createEmployee = async (data) => {
    const db = await getDB();

    const result = await db.run(
        `INSERT INTO employees (name, job_title, country, salary)
     VALUES (?, ?, ?, ?)`,
        data.name,
        data.jobTitle,
        data.country,
        data.salary
    );

    return { id: result.lastID };
};

export const getAllEmployees = async () => {
    const db = await getDB();
    return db.all(`SELECT * FROM employees`);
};

export const getEmployeeById = async (id) => {
    const db = await getDB();
    return db.get(`SELECT * FROM employees WHERE id = ?`, id);
};

export const updateEmployee = async (id, fields) => {
    const db = await getDB();

    await db.run(
        `UPDATE employees SET salary = ? WHERE id = ?`,
        fields.salary,
        id
    );
};

export const deleteEmployee = async (id) => {
    const db = await getDB();
    await db.run(`DELETE FROM employees WHERE id = ?`, id);
};

export const getCountrySalaryMetrics = async (country) => {
    const db = await getDB();

    return db.get(
        `
    SELECT 
      MIN(salary) as min,
      MAX(salary) as max,
      AVG(salary) as average
    FROM employees WHERE country = ?
    `,
        country
    );
};

export const getJobSalaryAverage = async (jobTitle) => {
    const db = await getDB();

    return db.get(
        `SELECT AVG(salary) as average FROM employees WHERE job_title = ?`,
        jobTitle
    );
};