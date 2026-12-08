# Power BI setup

1. Power BI Desktop → Get Data → Excel → choose `data/EduPro_Cleaned_Data.xlsx`.
2. Load Users, Teachers, Courses and Transactions.
3. Create one-to-many, single-direction relationships:
   - Users[UserID] → Transactions[UserID]
   - Courses[CourseID] → Transactions[CourseID]
   - Teachers[TeacherID] → Transactions[TeacherID]
4. Set TransactionDate to Date and Amount/CoursePrice to decimal number/currency only after confirming the dataset currency.
5. Add measures from DAX_Measures.txt.
6. Suggested pages: Overview (KPI cards and monthly trend); Courses (category, top courses, type and level); Payments (payment method); Teachers (rating and transaction count).
7. Add slicers for date, category, course type, level and payment method.
8. Save your report as EduPro_Analytics_Dashboard.pbix.

This package does not contain a PBIX file; create and save it in Power BI Desktop.
