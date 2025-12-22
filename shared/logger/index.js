export const logger = (req, res, next) => {
    console.info(`${req.method} ${req.originalUrl}`);
    next();
};
