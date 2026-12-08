# EduPro Online Platform – Data Analytics Internship Project

## Repository contents
- `data/`: cleaned workbook, source-table CSVs and joined analysis CSV.
- `python/`: executable Jupyter notebook for validation and EDA.
- `sql/`: SQLite-compatible schema and analytical queries.
- `powerbi/`: DAX measures and dashboard build instructions.
- `streamlit/`: Streamlit app source and requirements.
- `documentation/`: research paper draft and verified dataset metrics.
- `videos/`: scripts for the two required videos.

## Tools
Python, Pandas, NumPy, Matplotlib, Seaborn, SQL, Power BI and Streamlit.

## Getting started
1. Open `python/EduPro_Data_Analytics.ipynb` in Google Colab or Jupyter.
2. Upload the original workbook when prompted and run the notebook top to bottom.
3. Use `data/EduPro_Cleaned_Data.xlsx` in Power BI Desktop and follow `powerbi/PowerBI_Instructions.md`.
4. Import CSVs into SQLite and run `sql/EduPro_Analysis.sql`.
5. Run the Streamlit app using the instructions in `streamlit/README.md`.

## Important notes
- The original workbook's currency is not specified. Amounts are therefore shown in dataset units.
- Transaction Amount is not automatically equivalent to accounting revenue.
- Do not publish user email addresses in a public repository. The Email column is excluded from the cleaned export because it is not needed for analysis.
- The Power BI PBIX, GitHub publication, hosted deployment and video recordings must be completed by the project owner. This repository contains source files and instructions, not fabricated links or recordings.
