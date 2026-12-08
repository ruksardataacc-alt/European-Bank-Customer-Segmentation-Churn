-- SQLite-compatible EduPro schema. Import CSVs into these tables first.
CREATE TABLE Users (UserID TEXT PRIMARY KEY, UserName TEXT, Age INTEGER, Gender TEXT, Email TEXT);
CREATE TABLE Teachers (TeacherID TEXT PRIMARY KEY, TeacherName TEXT, Age INTEGER, Gender TEXT, Expertise TEXT, YearsOfExperience INTEGER, TeacherRating REAL);
CREATE TABLE Courses (CourseID TEXT PRIMARY KEY, CourseName TEXT, CourseCategory TEXT, CourseType TEXT, CourseLevel TEXT, CoursePrice REAL, CourseDuration REAL, CourseRating REAL);
CREATE TABLE Transactions (TransactionID TEXT PRIMARY KEY, UserID TEXT, CourseID TEXT, TransactionDate TEXT, Amount REAL, PaymentMethod TEXT, TeacherID TEXT);

-- Overall KPIs
SELECT COUNT(*) AS transaction_count, SUM(Amount) AS total_amount, AVG(Amount) AS average_amount FROM Transactions;
-- Monthly trend
SELECT strftime('%Y-%m', TransactionDate) AS month, SUM(Amount) AS total_amount FROM Transactions GROUP BY month ORDER BY month;
-- Top courses
SELECT c.CourseName, COUNT(*) AS transaction_count, SUM(t.Amount) AS total_amount FROM Transactions t JOIN Courses c USING(CourseID) GROUP BY c.CourseID ORDER BY transaction_count DESC LIMIT 10;
-- Category performance
SELECT c.CourseCategory, COUNT(*) AS transaction_count, SUM(t.Amount) AS total_amount FROM Transactions t JOIN Courses c USING(CourseID) GROUP BY c.CourseCategory ORDER BY total_amount DESC;
-- Payment methods
SELECT PaymentMethod, COUNT(*) AS transaction_count, SUM(Amount) AS total_amount FROM Transactions GROUP BY PaymentMethod ORDER BY transaction_count DESC;
-- Free vs paid
SELECT c.CourseType, COUNT(*) AS transaction_count, SUM(t.Amount) AS total_amount FROM Transactions t JOIN Courses c USING(CourseID) GROUP BY c.CourseType;
-- Course level
SELECT c.CourseLevel, COUNT(*) AS transaction_count, SUM(t.Amount) AS total_amount FROM Transactions t JOIN Courses c USING(CourseID) GROUP BY c.CourseLevel;
-- Teacher activity
SELECT te.TeacherName, te.TeacherRating, COUNT(t.TransactionID) AS transaction_count, SUM(t.Amount) AS total_amount FROM Teachers te LEFT JOIN Transactions t USING(TeacherID) GROUP BY te.TeacherID ORDER BY transaction_count DESC;
-- Integrity checks
SELECT COUNT(*) AS missing_users FROM Transactions t LEFT JOIN Users u USING(UserID) WHERE u.UserID IS NULL;
SELECT COUNT(*) AS missing_courses FROM Transactions t LEFT JOIN Courses c USING(CourseID) WHERE c.CourseID IS NULL;
SELECT COUNT(*) AS missing_teachers FROM Transactions t LEFT JOIN Teachers te USING(TeacherID) WHERE te.TeacherID IS NULL;
