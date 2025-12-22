import request from 'supertest';
import app from '../app.js';

describe('Employee CRUD', () => {
    it('should fail when creating employee without data', async () => {
        const res = await request(app).post('/employees').send({});
        expect(res.statusCode).toBe(422);
    });
});
