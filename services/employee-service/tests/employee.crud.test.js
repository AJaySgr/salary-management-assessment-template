import request from 'supertest'
import app from '../app.js'

describe('Employee CRUD', () => {
    it('should fail when creating employee without data', async () => {
        const res = await request(app).post('/employees').send({});
        expect(res.statusCode).toBe(422);
    });
});

it('should persist employee in database', async () => {
    const res = await request(app).post('/employees').send({
        name: 'Aman',
        jobTitle: 'Developer',
        country: 'India',
        salary: 100000,
    });

    expect(res.statusCode).toBe(201);
});

// it('should calculate salary for India', async () => {
//     const res = await request(app).get('/salary/1');
//     expect(res.body.net).toBe(90000);
// });

it('should create an employee and return 201', async () => {
    const res = await request(app)
        .post('/employees')
        .send({
            name: 'John Doe',
            jobTitle: 'Engineer',
            country: 'India',
            salary: 100000,
        });

    expect(res.statusCode).toBe(201);
    expect(res.body).toHaveProperty('id');
});

it('should return list of employees', async () => {
    const res = await request(app).get('/employees/list');

    expect(res.statusCode).toBe(200);
    expect(Array.isArray(res.body)).toBe(true);
});

it('should return 404 for non existing employee', async () => {
    const res = await request(app).get('/employees/9999');
    expect(res.statusCode).toBe(404);
});

it('should update employee salary', async () => {
    const res = await request(app)
        .put('/employees/1')
        .send({ salary: 120000 });

    expect(res.statusCode).toBe(200);
});

it('should delete employee', async () => {
    const res = await request(app).delete('/employees/1');
    expect(res.statusCode).toBe(204);
});

