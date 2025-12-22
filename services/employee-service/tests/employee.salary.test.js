import request from 'supertest';
import app from '../app.js';

describe('Salary calculation', () => {
    it('should calculate salary for Indian employee', async () => {
        const res = await request(app).get('/employees/1/salary');

        expect(res.statusCode).toBe(200);
        expect(res.body.net).toBe(90000);
        expect(res.body.deduction).toBe(10000);
    });
    it('should return net=gross for unknown country', async () => {
        const res = await request(app).get('/employees/1/salary');

        expect(res.statusCode).toBe(200);
        expect(res.body.deduction).toBe(0);
    });

});
