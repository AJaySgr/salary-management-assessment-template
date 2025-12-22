import Joi from 'joi';

export const employeeSchema = Joi.object({
    name: Joi.string().required(),
    jobTitle: Joi.string().required(),
    country: Joi.string().required(),
    salary: Joi.number().required(),
});
