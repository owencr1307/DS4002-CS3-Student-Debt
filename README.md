# DS4002-CS3-Student-Debt
# Understanding the Growth of U.S. Federal Student Loan Debt

## Overview

This case study was developed for DS 4002 at the University of
Virginia and is designed for second-year undergraduate students.

Students will investigate historical trends in U.S. federal
student loan debt from FY2007 through FY2026 Q3 using data
published by the U.S. Department of Education.

## Research Question

How has U.S. federal student loan debt changed since 2007,
and to what extent has this growth been driven by changes
in borrower counts and average outstanding balances?

## Repository Contents

- [Hook Document](Hook.pdf): Introduction and motivation.
- [Rubric](Rubric.pdf): Assignment instructions and assessment criteria.
- [DATA](DATA/): Original dataset, cleaned dataset, and data dictionary.
- [SCRIPTS](SCRIPTS/): Python scripts for cleaning and analyzing the data.
- [SUPPLEMENTAL_MATERIALS](SUPPLEMENTAL_MATERIALS/): Background reading and technical documentation.
- [REFERENCES](REFERENCES.md): Data sources and additional resources.

## Software Requirements

- Python 3
- pandas
- numpy
- matplotlib
- xlrd

## Instructions for Google Colab

1. Open a new notebook at https://colab.research.google.com/.
2. Run the following code to download the repository:

```python
!git clone https://github.com/owencr1307/DS4002-CS3-Student-Debt.git
%cd DS4002-CS3-Student-Debt
```

3. Install the required Python packages:

```python
!pip install pandas numpy matplotlib xlrd
```

4. Run the data cleaning script:

```python
!python SCRIPTS/01_clean_data.py
```

5. Run the analysis script:

```python
!python SCRIPTS/02_student_debt_analysis.py
```

6. Review the printed results and the three visualizations
generated in the OUTPUT folder.

7. Interpret your findings and complete the analytical report
according to the assignment rubric.

## Expected Deliverable

Students will reproduce the provided analysis using Google Colab and submit a PDF containing the three generated visualizations, short answers to the interpretation questions, and references. No original Python code or additional data collection is required. Refer to the rubric for specific requirements.

## Data Source

The data comes from the Federal Student Aid Portfolio Summary
published by the U.S. Department of Education.

https://studentaid.gov/data-center/student/portfolio

## Acknowledgments

This case study is adapted from a DS 4002 group project
completed in Fall 2026.

Original project repository:

https://github.com/msoly25/DS_4002-Project-2-MI3
