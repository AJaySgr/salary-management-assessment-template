export const validate = (schema, property = 'body') => {
    return (req, res, next) => {
        const { error } = schema.validate(req[property], {
            abortEarly: true,
            allowUnknown: false,
        });

        if (error) {
            return res.status(422).json({
                status: 'error',
                message: 'Validation failed',
                details: error.details[0].message,
            });
        }

        next();
    };
};
