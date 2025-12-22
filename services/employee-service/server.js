import app from './app.js';
import { migrate } from './config/migrate.js';

const PORT = process.env.PORT || 3000;

(async () => {
    await migrate();
    app.listen(PORT, () => {
        console.info(`Employee service running on ${PORT}`);
    });
})();
