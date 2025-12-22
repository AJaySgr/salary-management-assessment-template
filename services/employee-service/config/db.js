import sqlite3 from 'sqlite3';
import { open } from 'sqlite';

export const getDB = async () => {
    return open({
        filename: './employee.db',
        driver: sqlite3.Database,
    });
};
