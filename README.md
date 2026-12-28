<div align="center">

# 🏦 Bank Loan Report

**Tracking loan applications, funding, repayments and loan quality**

![SQL](https://img.shields.io/badge/SQL-Analysis-336791)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811)
![Tableau](https://img.shields.io/badge/Tableau-Dashboard-E97627)
![Excel](https://img.shields.io/badge/Excel-Dashboard-217346)
![Python](https://img.shields.io/badge/Python-Analysis-3776AB)

</div>

## 🎯 Objective

A lender needs to know how much it is lending, how much is coming back and how many loans are going bad. This project answers that with interactive dashboards built on 38,576 loan records.

## 🔄 Workflow

```mermaid
flowchart LR
    A[("📄 Loan dataset<br/>38,576 records")] --> B["🗄️ SQL<br/>KPI queries"]
    A --> C["🐍 Python<br/>analysis"]
    A --> D["📊 Dashboards"]
    D --> P["Power BI"]
    D --> T["Tableau"]
    D --> E["Excel"]
    B --> I["💡 Insights<br/>loan quality, demand, repayments"]
    C --> I
    P --> I
    T --> I
    E --> I
```

## 📊 Headline numbers

| Metric | Total | Latest month | Change on previous month |
|---|---|---|---|
| Loan applications | 38.6K | 4.3K | +6.9% |
| Funded amount | $435.8M | $54.0M | +13.0% |
| Amount received | $473.1M | $58.1M | +15.8% |
| Average interest rate | 12.0% | 12.4% | +3.5% |
| Average DTI | 13.3% | 13.7% | +2.7% |

*DTI is the debt-to-income ratio.*

## ✅ Good loans vs ❌ bad loans

| | Good (Fully Paid, Current) | Bad (Charged Off) |
|---|---|---|
| Share of applications | 86.2% | 13.8% |
| Applications | 33.2K | 5.3K |
| Funded | $370.2M | $65.5M |
| Received | $435.8M | $37.3M |

## 💡 Key insights

- **Bad loans are costly:** only about 57% of the money funded to them has come back.
- **Demand is rising:** monthly applications grew from 2.3K in January to 4.3K in December.
- **Debt consolidation leads:** about 18K applications, far ahead of credit cards at 5K.
- **Shorter terms are preferred:** 73.2% of loans run for 36 months.
- **Most borrowers rent or have a mortgage:** 18.4K rent and 17.2K have a mortgage.

## 🖥️ Power BI dashboard

**Summary:** key figures and loan status

![Power BI summary](screenshots/power_bi_1.png)

**Overview:** trends by month, state, term, purpose and more

![Power BI overview](screenshots/power_bi_2.png)

**Details:** loan-level records with filters

![Power BI details](screenshots/power_bi_3.png)

## 📈 Tableau dashboard

<details>
<summary><b>Click to view the Tableau version</b></summary>

![Tableau summary](screenshots/tb_1.png)

![Tableau overview](screenshots/tb_2.png)

![Tableau details](screenshots/tb_3.png)

</details>

## 📁 Project files

| File | What it is |
|---|---|
| `financial_loan.csv` | Dataset |
| `SQL Query Doc.docx` | SQL queries |
| `Bank Loan Analysis.pbix` | Power BI dashboard |
| `Bank Loan Report Tableau.twb` | Tableau workbook |
| `Excel Dashboard and Design.xlsx` | Excel dashboard |
| `Bank Loan Report Project Python/` | Python analysis |

## 👤 Author

**Keshav Khanna**
