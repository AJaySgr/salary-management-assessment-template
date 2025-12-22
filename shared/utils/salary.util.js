export const calculateNetSalary = (salary, country) => {
    let rate = 0;

    if (country === 'India') rate = 0.1;
    else if (country === 'United States') rate = 0.12;

    const deduction = salary * rate;
    return { deduction, net: salary - deduction };
};
