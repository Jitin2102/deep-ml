-- Employees per department
SELECT department_id, COUNT(*) AS headcount
FROM employees
Group by department_id
