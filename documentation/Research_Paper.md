# EduPro Online Learning Platform: Data Analytics and Business Insights

**Project type:** Internship data analytics project  
**Dataset:** EduPro Online Platform.xlsx  
**Transaction date range:** 2025-01-01 to 2025-12-30

## Abstract
This project analyses an online learning platform workbook containing user, teacher, course and transaction records. Python supports data preparation and exploratory analysis, SQL supports structured querying, and Power BI supports interactive reporting. The workbook contains 3,000 users, 60 teachers, 60 courses and 10,000 transactions.

## 1. Introduction
Online learning platforms create data about learners, instructors, course catalogues and transactions. Analysing these records can help describe platform activity, course engagement and transaction patterns. This project combines the four workbook sheets into a reproducible analytics workflow.

## 2. Objectives
- Inspect the source tables and assess data quality.
- Prepare consistent data for analysis.
- Describe transaction patterns by time, course, category and payment method.
- Create reusable SQL queries and Power BI measures.
- Demonstrate findings through a dashboard and Streamlit application.

## 3. Dataset and methodology
The workbook contains Users (3,000 rows), Teachers (60), Courses (60) and Transactions (10,000). Transactions references the other tables using UserID, CourseID and TeacherID. The cleaning workflow trims surrounding whitespace in text fields and parses TransactionDate. It retains all source rows and checks missing values, duplicates and key references.

## 4. Initial data-quality checks
The four source tables contain 0 missing cells and 0 duplicate full rows in the initial check. Key uniqueness and foreign-key integrity are also checked in the accompanying notebook. No rows are removed by the cleaning script.

## 5. Descriptive findings from the supplied workbook
- Transaction records: 10,000.
- Sum of Amount: 911,323.47.
- Positive-amount records: 3,597.
- Zero-amount records: 6,403.
- Average Amount per record: 91.13.
- Course catalogue: 38 free courses and 22 paid courses.
- Transaction date range: 2025-01-01 to 2025-12-30.

The workbook does not specify currency, so the amount is reported in dataset units rather than assigning a currency. “Transaction amount” is used rather than asserting accounting revenue. Zero-amount transactions are included in transaction counts.

## 6. Tools
Python (Pandas, NumPy, Matplotlib and Seaborn) is used for preparation and EDA. SQL is used for joins, aggregations and integrity checks. Power BI is used for data modelling, DAX measures, filters and reporting. Streamlit provides a lightweight interactive demonstration app.

## 7. Limitations
The analysis is limited to the supplied fields and dates. Currency, refund treatment, tax treatment and accounting recognition are not defined. The meaning of repeated user-course pairs is not specified. The results are descriptive and should not be interpreted as causal or generalized beyond this dataset without further evidence.

## 8. Conclusion
The workbook supports an end-to-end analytics demonstration covering data validation, cleaning, exploratory analysis, SQL querying and interactive reporting. The final dashboard should clearly distinguish transaction counts from the sum of transaction Amount and disclose the dataset limitations.

## Reproducibility
Include the cleaned workbook and CSVs, notebook, SQL script, DAX measures, Streamlit source and this report in the GitHub repository. Update this paper with the final charts and verified findings after running the notebook and completing the dashboard.
