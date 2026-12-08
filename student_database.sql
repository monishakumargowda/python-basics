-- Create Student Table
CREATE TABLE Students (
    id INT,
    name VARCHAR(50),
    age INT,
    marks INT
);

-- Insert Student Details
INSERT INTO Students VALUES
(1, 'Monisha', 23, 85),
(2, 'Rahul', 22, 90),
(3, 'Priya', 21, 78),
(4, 'Arun', 24, 65);

-- Display All Students
SELECT * FROM Students;

-- Display Students Scoring Above 80
SELECT * FROM Students
WHERE marks > 80;

-- Display Students in Descending Order
SELECT * FROM Students
ORDER BY marks DESC;
