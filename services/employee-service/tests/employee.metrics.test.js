import request from 'supertest';
import app from '../app.js';

describe('Salary metrics', () => {
    it('should return salary metrics for country', async () => {
        const res = await request(app).get('/employees/metrics/country/India');

        expect(res.statusCode).toBe(200);
        expect(res.body).toHaveProperty('min');
        expect(res.body).toHaveProperty('max');
        expect(res.body).toHaveProperty('average');
    });

    it('should return average salary by job title', async () => {
        const res = await request(app).get('/employees/metrics/job/Engineer');

        expect(res.statusCode).toBe(200);
        expect(res.body).toHaveProperty('average');
    });

    it('should return empty metrics for invalid country', async () => {
        const res = await request(app).get('/employees/metrics/country/Narnia');

        expect(res.statusCode).toBe(200);
        expect(res.body.min).toBeNull();
    });

});
