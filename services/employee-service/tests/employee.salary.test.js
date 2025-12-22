import request from 'supertest';
import app from '../app.js';

describe('Salary calculation', () => {

    it('should calculate salary for Indian employee', async () => {
        // create employee via API
        const createRes = await request(app)
            .post('/employees')
            .send({
                name: 'Test User',
                jobTitle: 'Engineer',
                country: 'India',
                salary: 100000
            });

        const empId = createRes.body.id;

        // calculate salary
        const res = await request(app).get(`/employees/${empId}/salary`);

        expect(res.statusCode).toBe(200);
        expect(res.body.net).toBe(90000);
        expect(res.body.deduction).toBe(10000);
    });
    it('should calculate salary for Indian employee', async () => {
        //Create employee
        const createRes = await request(app)
            .post('/employees')
            .send({
                name: 'Test User',
                jobTitle: 'Engineer',
                country: 'India',
                salary: 100000
            });

        expect(createRes.statusCode).toBe(201);

        const empId = createRes.body.id;

        // Calculate salary
        const res = await request(app).get(`/employees/${empId}/salary`);

        expect(res.statusCode).toBe(200);
        expect(res.body.net).toBe(90000);
        expect(res.body.deduction).toBe(10000);
    });
});
