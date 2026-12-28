# BANK LOAN ANALYSIS
#IMPORT LIBRARIES

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import warnings
import plotly_express as px

df=pd.read_excel("C:/Users/ADMIN/OneDrive/Desktop/DA PROJECT/financial_loan (1).xlsx")
print(df.head())
print(df.tail())

#META DATA OF DATA

print("No of Rows",df.shape[0])
print("No of Columns",df.shape[1])

#DATA TYPES
print(df.dtypes)

## KPI'S
#Total Loan Applications

total_loan_applications= df['id'].count()
print("Total Loan Applications",total_loan_applications)

# MTD Total Loan Applications
latest_issue_date = df['issue_date'].max()
latest_year = latest_issue_date.year
latest_month = latest_issue_date.month

mtd_data= df[(df['issue_date'].dt.year == latest_year)&(df['issue_date'].dt.month==latest_month)]
mtd_loan_applications= mtd_data['id'].count()
print(f" MTD Total Loan Applications(for {latest_issue_date.strftime('%B %Y')}):{mtd_loan_applications}")

# Total Funded Amount
total_funded_amount= df['loan_amount'].sum()
total_funded_amount_millions= total_funded_amount/1000000
print("Total Funded Amount:${:.2f}M".format(total_funded_amount_millions))

# MTD Total Funded Amount
latest_issue_date = df['issue_date'].max()
latest_year = latest_issue_date.year
latest_month = latest_issue_date.month

mtd_data= df[(df['issue_date'].dt.year == latest_year)&(df['issue_date'].dt.month==latest_month)]
mtd_total_funded_amount= mtd_data['loan_amount'].sum()
mtd_total_funded_amount_millions= mtd_total_funded_amount/1000000
print("MTD Total Funded Amount: ${:.2f}M".format(mtd_total_funded_amount_millions))

#Total Amount Received
total_amount_Received= df['total_payment'].sum()
total_amount_received_millions= total_funded_amount/1000000
print("Total Amount Recieved: ${:.2f}M".format(total_amount_received_millions))

#MTD Total Amount Received
latest_issue_date = df['issue_date'].max()
latest_year = latest_issue_date.year
latest_month = latest_issue_date.month

mtd_data= df[(df['issue_date'].dt.year == latest_year)&(df['issue_date'].dt.month==latest_month)]
mtd_total_amount_received = mtd_data['total_payment'].sum()
mtd_total_amount_received_millions= mtd_total_amount_received/1000000
print("MTD Total Amount Received  : ${:.2f}M".format(mtd_total_amount_received_millions))

#Average Interest Rate
average_interest_rate= df["int_rate"].mean()*100
print("Average Int Rate:{:.2f}%".format(average_interest_rate))

#Average DTI Debt To Income Ratio
average_dti= df["dti"].mean()*100
print("Average DTI:{:.2f}%".format(average_dti))

#Good Loan Metrics
good_loans= df[df['loan_status'].isin(["Fully Paid","Current"])]

total_loan_applications=df['id'].count()

good_loan_applications = good_loans['id'].count()
good_loan_funded_amount = good_loans['loan_amount'].sum()
good_loan_received = good_loans['total_payment'].sum()

good_loan_funded_amount_millions = good_loan_funded_amount/1000000
good_loan_received_millions = good_loan_received/1000000

good_loan_percentage = (good_loan_applications/ total_loan_applications)*100

print("Good Loan Applications:",good_loan_applications)
print("Good Loan Funded Amount (in Millions): ${:.2f}M".format(good_loan_funded_amount_millions))
print("Good Loan Total Received (in Millions): ${:.2f}M".format(good_loan_received_millions))
print("Percentage of Good Loan Applications: {:.2f}%".format(good_loan_percentage))

# Bad Loan Metrics

bad_loans= df[df['loan_status'].isin(["Charged Off"])]

total_loan_applications=df['id'].count()

bad_loan_applications = bad_loans['id'].count()
bad_loan_funded_amount = bad_loans['loan_amount'].sum()
bad_loan_received = bad_loans['total_payment'].sum()

bad_loan_funded_amount_millions = bad_loan_funded_amount/1000000
bad_loan_received_millions = bad_loan_received/1000000

bad_loan_percentage = (bad_loan_applications/ total_loan_applications)*100

print("Bad Loan Applications:",bad_loan_applications)
print("Bad Loan Funded Amount (in Millions): ${:.2f}M".format(bad_loan_funded_amount_millions))
print("Bad Loan Total Received (in Millions): ${:.2f}M".format(bad_loan_received_millions))
print("Percentage of Bad Loan Applications: {:.2f}%".format(bad_loan_percentage))

#VISUALIZATION
#Monthly Trends By Issue Date for total funded Amount
df['issue_date'] = pd.to_datetime(df['issue_date'])

monthly_funded_amount = df.groupby(df['issue_date'].dt.to_period('M'))['loan_amount'].sum()
monthly_funded_amount_millions = monthly_funded_amount / 1000000
month_names = monthly_funded_amount_millions.index.strftime('%b %Y')

plt.figure(figsize=(11, 5))
plt.plot(month_names, monthly_funded_amount_millions.values, marker='o', linewidth=2.5, color='#1F4E79', markerfacecolor='white', markeredgewidth=2)
plt.fill_between(month_names, monthly_funded_amount_millions.values, color='#2E75B6', alpha=0.25)

for i, value in enumerate(monthly_funded_amount_millions.values):
    plt.text(i, value + 0.8, "{:.1f}M".format(value), ha='center', fontsize=9, color='#1F4E79', weight='bold')

plt.title('Monthly Trend of Total Funded Amount by Issue Date', fontsize=14, weight='bold', color='#1F4E79')
plt.xlabel('Issue Month')
plt.ylabel('Total Funded Amount (in Millions $)')
plt.xticks(rotation=45)
plt.ylim(0, monthly_funded_amount_millions.max() * 1.15)
plt.grid(True, axis='y', linestyle='--', alpha=0.3)
plt.tight_layout()
plt.show()

#Monthly Trends By Issue Date for total amount Received

df['issue_date'] = pd.to_datetime(df['issue_date'])

monthly_amount_received = df.groupby(df['issue_date'].dt.to_period('M'))['total_payment'].sum()
monthly_amount_received_millions = monthly_amount_received / 1000000
month_names = monthly_amount_received_millions.index.strftime('%b %Y')

plt.figure(figsize=(11, 5))
plt.plot(month_names, monthly_amount_received_millions.values, marker='o', linewidth=2.5, color='#1B7F5C', markerfacecolor='white', markeredgewidth=2)
plt.fill_between(month_names, monthly_amount_received_millions.values, color='#3CB88A', alpha=0.25)

for i, value in enumerate(monthly_amount_received_millions.values):
    plt.text(i, value + 0.8, "{:.2f}M".format(value), ha='center', fontsize=9, color='#1B7F5C', weight='bold')

plt.title('Monthly Trend of Total Amount Received by Issue Date', fontsize=14, weight='bold', color='#1B7F5C')
plt.xlabel('Issue Month')
plt.ylabel('Total Amount Received (in Millions $)')
plt.xticks(rotation=45)
plt.ylim(0, monthly_amount_received_millions.max() * 1.15)
plt.grid(True, axis='y', linestyle='--', alpha=0.3)
plt.tight_layout()
plt.show()

#Monthly Trends By Issue Date for total loan applications

df['issue_date'] = pd.to_datetime(df['issue_date'])

monthly_loan_applications = df.groupby(df['issue_date'].dt.to_period('M'))['id'].count()
month_names = monthly_loan_applications.index.strftime('%b %Y')

plt.figure(figsize=(11, 5))
plt.plot(month_names, monthly_loan_applications.values, marker='o', linewidth=2.5, color='#6A3D9A', markerfacecolor='white', markeredgewidth=2)
plt.fill_between(month_names, monthly_loan_applications.values, color='#A97FD0', alpha=0.25)

for i, value in enumerate(monthly_loan_applications.values):
    plt.text(i, value + monthly_loan_applications.max() * 0.02, "{:,}".format(value), ha='center', fontsize=9, color='#6A3D9A', weight='bold')

plt.title('Monthly Trend of Total Loan Applications by Issue Date', fontsize=14, weight='bold', color='#6A3D9A')
plt.xlabel('Issue Month')
plt.ylabel('Total Loan Applications')
plt.xticks(rotation=45)
plt.ylim(0, monthly_loan_applications.max() * 1.15)
plt.grid(True, axis='y', linestyle='--', alpha=0.3)
plt.tight_layout()
plt.show()

#2 KPI
#Regional Analysis by state for Total Funded Amount
# 1. Total Funded Amount by State

state_funded_amount = df.groupby('address_state')['loan_amount'].sum().sort_values(ascending=True)
state_funded_amount_millions = state_funded_amount / 1000000

plt.figure(figsize=(10, 14))
plt.barh(state_funded_amount_millions.index, state_funded_amount_millions.values, color='#C55A11')

for i, value in enumerate(state_funded_amount_millions.values):
    plt.text(value + state_funded_amount_millions.max() * 0.01, i, "{:.2f}M".format(value), va='center', fontsize=8, color='#C55A11', weight='bold')

plt.title('Total Funded Amount by State', fontsize=14, weight='bold', color='#C55A11')
plt.xlabel('Total Funded Amount (in Millions $)')
plt.ylabel('State')
plt.xlim(0, state_funded_amount_millions.max() * 1.12)
plt.grid(True, axis='x', linestyle='--', alpha=0.3)
plt.tight_layout()
plt.show()

# 2. Total Amount Received by State
state_amount_received = df.groupby('address_state')['total_payment'].sum().sort_values(ascending=True)
state_amount_received_millions = state_amount_received / 1000000

plt.figure(figsize=(10, 14))
plt.barh(state_amount_received_millions.index, state_amount_received_millions.values, color='#0E7C86')

for i, value in enumerate(state_amount_received_millions.values):
    plt.text(value + state_amount_received_millions.max() * 0.01, i, "{:.2f}M".format(value), va='center', fontsize=8, color='#0E7C86', weight='bold')

plt.title('Total Amount Received by State', fontsize=14, weight='bold', color='#0E7C86')
plt.xlabel('Total Amount Received (in Millions $)')
plt.ylabel('State')
plt.xlim(0, state_amount_received_millions.max() * 1.12)
plt.grid(True, axis='x', linestyle='--', alpha=0.3)
plt.tight_layout()
plt.show()

# 3. Total Loan Applications by State
state_loan_applications = df.groupby('address_state')['id'].count().sort_values(ascending=True)

plt.figure(figsize=(10, 14))
plt.barh(state_loan_applications.index, state_loan_applications.values, color='#B03A48')

for i, value in enumerate(state_loan_applications.values):
    plt.text(value + state_loan_applications.max() * 0.01, i, "{:,}".format(value), va='center', fontsize=8, color='#B03A48', weight='bold')

plt.title('Total Loan Applications by State', fontsize=14, weight='bold', color='#B03A48')
plt.xlabel('Total Loan Applications')
plt.ylabel('State')
plt.xlim(0, state_loan_applications.max() * 1.12)
plt.grid(True, axis='x', linestyle='--', alpha=0.3)
plt.tight_layout()
plt.show()

# LOAN TERM ANALYSIS

# 1. Total Funded Amount by Loan Term
term_funded_amount = df.groupby('term')['loan_amount'].sum()
term_funded_amount_millions = term_funded_amount / 1000000

plt.figure(figsize=(7, 7))
wedges, texts, autotexts = plt.pie(term_funded_amount_millions.values, labels=term_funded_amount_millions.index,
        colors=['#B8860B', '#F0D58C'],
        autopct=lambda p: "{:.2f}%\n${:.2f}M".format(p, p * term_funded_amount_millions.sum() / 100),
        startangle=90, pctdistance=0.78, wedgeprops={'width': 0.4, 'edgecolor': 'white', 'linewidth': 2},
        textprops={'fontsize': 11, 'weight': 'bold'})
autotexts[0].set_color('white')
plt.text(0, 0, "Total\n${:.2f}M".format(term_funded_amount_millions.sum()), ha='center', va='center', fontsize=14, weight='bold', color='#B8860B')
plt.title('Total Funded Amount by Loan Term', fontsize=14, weight='bold', color='#B8860B')
plt.tight_layout()
plt.show()

# 2. Total Amount Received by Loan Term
term_amount_received = df.groupby('term')['total_payment'].sum()
term_amount_received_millions = term_amount_received / 1000000

plt.figure(figsize=(7, 7))
wedges, texts, autotexts = plt.pie(term_amount_received_millions.values, labels=term_amount_received_millions.index,
        colors=['#3B4CCA', '#A9B2EE'],
        autopct=lambda p: "{:.2f}%\n${:.2f}M".format(p, p * term_amount_received_millions.sum() / 100),
        startangle=90, pctdistance=0.78, wedgeprops={'width': 0.4, 'edgecolor': 'white', 'linewidth': 2},
        textprops={'fontsize': 11, 'weight': 'bold'})
autotexts[0].set_color('white')
plt.text(0, 0, "Total\n${:.2f}M".format(term_amount_received_millions.sum()), ha='center', va='center', fontsize=14, weight='bold', color='#3B4CCA')
plt.title('Total Amount Received by Loan Term', fontsize=14, weight='bold', color='#3B4CCA')
plt.tight_layout()
plt.show()

# 3. Total Loan Applications by Loan Term
term_loan_applications = df.groupby('term')['id'].count()

plt.figure(figsize=(7, 7))
wedges, texts, autotexts = plt.pie(term_loan_applications.values, labels=term_loan_applications.index,
        colors=['#A8328A', '#E2A9D3'],
        autopct=lambda p: "{:.2f}%\n{:,}".format(p, int(round(p * term_loan_applications.sum() / 100))),
        startangle=90, pctdistance=0.78, wedgeprops={'width': 0.4, 'edgecolor': 'white', 'linewidth': 2},
        textprops={'fontsize': 11, 'weight': 'bold'})
autotexts[0].set_color('white')
plt.text(0, 0, "Total\n{:,}".format(term_loan_applications.sum()), ha='center', va='center', fontsize=14, weight='bold', color='#A8328A')
plt.title('Total Loan Applications by Loan Term', fontsize=14, weight='bold', color='#A8328A')
plt.tight_layout()
plt.show()

# EMPLOYEE LENGTH ANALYSIS

# Order of employee length categories (so bars run from shortest to longest)
emp_length_order = ['< 1 year', '1 year', '2 years', '3 years', '4 years', '5 years', '6 years', '7 years', '8 years', '9 years', '10+ years']

# 1. Total Funded Amount by Employee Length
emp_funded_amount = df.groupby('emp_length')['loan_amount'].sum().reindex(emp_length_order)
emp_funded_amount_millions = emp_funded_amount / 1000000

plt.figure(figsize=(11, 5))
plt.bar(emp_funded_amount_millions.index, emp_funded_amount_millions.values, color='#0096C7')

for i, value in enumerate(emp_funded_amount_millions.values):
    plt.text(i, value + emp_funded_amount_millions.max() * 0.01, "{:.2f}M".format(value), ha='center', fontsize=9, color='#0096C7', weight='bold')

plt.title('Total Funded Amount by Employee Length', fontsize=14, weight='bold', color='#0096C7')
plt.xlabel('Employee Length')
plt.ylabel('Total Funded Amount (in Millions $)')
plt.xticks(rotation=45)
plt.ylim(0, emp_funded_amount_millions.max() * 1.12)
plt.grid(True, axis='y', linestyle='--', alpha=0.3)
plt.tight_layout()
plt.show()

# 2. Total Amount Received by Employee Length
emp_amount_received = df.groupby('emp_length')['total_payment'].sum().reindex(emp_length_order)
emp_amount_received_millions = emp_amount_received / 1000000

plt.figure(figsize=(11, 5))
plt.bar(emp_amount_received_millions.index, emp_amount_received_millions.values, color='#7A8B1E')

for i, value in enumerate(emp_amount_received_millions.values):
    plt.text(i, value + emp_amount_received_millions.max() * 0.01, "{:.2f}M".format(value), ha='center', fontsize=9, color='#7A8B1E', weight='bold')

plt.title('Total Amount Received by Employee Length', fontsize=14, weight='bold', color='#7A8B1E')
plt.xlabel('Employee Length')
plt.ylabel('Total Amount Received (in Millions $)')
plt.xticks(rotation=45)
plt.ylim(0, emp_amount_received_millions.max() * 1.12)
plt.grid(True, axis='y', linestyle='--', alpha=0.3)
plt.tight_layout()
plt.show()

# 3. Total Loan Applications by Employee Length
emp_loan_applications = df.groupby('emp_length')['id'].count().reindex(emp_length_order)

plt.figure(figsize=(11, 5))
plt.bar(emp_loan_applications.index, emp_loan_applications.values, color='#7B4B2A')

for i, value in enumerate(emp_loan_applications.values):
    plt.text(i, value + emp_loan_applications.max() * 0.01, "{:,}".format(value), ha='center', fontsize=9, color='#7B4B2A', weight='bold')

plt.title('Total Loan Applications by Employee Length', fontsize=14, weight='bold', color='#7B4B2A')
plt.xlabel('Employee Length')
plt.ylabel('Total Loan Applications')
plt.xticks(rotation=45)
plt.ylim(0, emp_loan_applications.max() * 1.12)
plt.grid(True, axis='y', linestyle='--', alpha=0.3)
plt.tight_layout()
plt.show()

# LOAN PURPOSE ANALYSIS

# 1. Total Funded Amount by Loan Purpose
purpose_funded_amount = df.groupby('purpose')['loan_amount'].sum().sort_values(ascending=True)
purpose_funded_amount_millions = purpose_funded_amount / 1000000
purpose_labels = purpose_funded_amount_millions.index.str.replace('_', ' ').str.title()

plt.figure(figsize=(10, 7))
plt.barh(purpose_labels, purpose_funded_amount_millions.values, color='#D81B60')

for i, value in enumerate(purpose_funded_amount_millions.values):
    plt.text(value + purpose_funded_amount_millions.max() * 0.01, i, "{:.2f}M".format(value), va='center', fontsize=9, color='#D81B60', weight='bold')

plt.title('Total Funded Amount by Loan Purpose', fontsize=14, weight='bold', color='#D81B60')
plt.xlabel('Total Funded Amount (in Millions $)')
plt.ylabel('Loan Purpose')
plt.xlim(0, purpose_funded_amount_millions.max() * 1.12)
plt.grid(True, axis='x', linestyle='--', alpha=0.3)
plt.tight_layout()
plt.show()

# 2. Total Amount Received by Loan Purpose
purpose_amount_received = df.groupby('purpose')['total_payment'].sum().sort_values(ascending=True)
purpose_amount_received_millions = purpose_amount_received / 1000000
purpose_labels = purpose_amount_received_millions.index.str.replace('_', ' ').str.title()

plt.figure(figsize=(10, 7))
plt.barh(purpose_labels, purpose_amount_received_millions.values, color='#455A64')

for i, value in enumerate(purpose_amount_received_millions.values):
    plt.text(value + purpose_amount_received_millions.max() * 0.01, i, "{:.2f}M".format(value), va='center', fontsize=9, color='#455A64', weight='bold')

plt.title('Total Amount Received by Loan Purpose', fontsize=14, weight='bold', color='#455A64')
plt.xlabel('Total Amount Received (in Millions $)')
plt.ylabel('Loan Purpose')
plt.xlim(0, purpose_amount_received_millions.max() * 1.12)
plt.grid(True, axis='x', linestyle='--', alpha=0.3)
plt.tight_layout()
plt.show()

# 3. Total Loan Applications by Loan Purpose
purpose_loan_applications = df.groupby('purpose')['id'].count().sort_values(ascending=True)
purpose_labels = purpose_loan_applications.index.str.replace('_', ' ').str.title()

plt.figure(figsize=(10, 7))
plt.barh(purpose_labels, purpose_loan_applications.values, color='#7CB342')

for i, value in enumerate(purpose_loan_applications.values):
    plt.text(value + purpose_loan_applications.max() * 0.01, i, "{:,}".format(value), va='center', fontsize=9, color='#7CB342', weight='bold')

plt.title('Total Loan Applications by Loan Purpose', fontsize=14, weight='bold', color='#7CB342')
plt.xlabel('Total Loan Applications')
plt.ylabel('Loan Purpose')
plt.xlim(0, purpose_loan_applications.max() * 1.12)
plt.grid(True, axis='x', linestyle='--', alpha=0.3)
plt.tight_layout()
plt.show()

# HOME OWNERSHIP ANALYSIS (HEATMAP: Home Ownership vs Loan Status)

# 1. Total Funded Amount by Home Ownership
home_funded_amount = df.pivot_table(index='home_ownership', columns='loan_status', values='loan_amount', aggfunc='sum', fill_value=0)
home_funded_amount_millions = home_funded_amount / 1000000

plt.figure(figsize=(9, 5))
sns.heatmap(home_funded_amount_millions, annot=True, fmt='.2f', cmap='YlGnBu', linewidths=1, linecolor='white',
            cbar_kws={'label': 'Total Funded Amount (in Millions $)'})
plt.title('Total Funded Amount by Home Ownership and Loan Status', fontsize=14, weight='bold')
plt.xlabel('Loan Status')
plt.ylabel('Home Ownership')
plt.yticks(rotation=0)
plt.tight_layout()
plt.show()

# 2. Total Amount Received by Home Ownership
home_amount_received = df.pivot_table(index='home_ownership', columns='loan_status', values='total_payment', aggfunc='sum', fill_value=0)
home_amount_received_millions = home_amount_received / 1000000

plt.figure(figsize=(9, 5))
sns.heatmap(home_amount_received_millions, annot=True, fmt='.2f', cmap='YlOrBr', linewidths=1, linecolor='white',
            cbar_kws={'label': 'Total Amount Received (in Millions $)'})
plt.title('Total Amount Received by Home Ownership and Loan Status', fontsize=14, weight='bold')
plt.xlabel('Loan Status')
plt.ylabel('Home Ownership')
plt.yticks(rotation=0)
plt.tight_layout()
plt.show()

# 3. Total Loan Applications by Home Ownership
home_loan_applications = df.pivot_table(index='home_ownership', columns='loan_status', values='id', aggfunc='count', fill_value=0)

plt.figure(figsize=(9, 5))
sns.heatmap(home_loan_applications, annot=True, fmt=',d', cmap='PuRd', linewidths=1, linecolor='white',
            cbar_kws={'label': 'Total Loan Applications'})
plt.title('Total Loan Applications by Home Ownership and Loan Status', fontsize=14, weight='bold')
plt.xlabel('Loan Status')
plt.ylabel('Home Ownership')
plt.yticks(rotation=0)
plt.tight_layout()
plt.show()



