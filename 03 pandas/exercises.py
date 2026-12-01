# **** Salaries Exercises ****
# Import pandas as pd.
from numpy.core.defchararray import upper
import pandas as pd
from sqlalchemy import asc

# Read Salaries.csv as a dataframe called sal.
data = pd.read_csv('Salaries.csv')
# print(data)

# Check the head of the DataFrame.
print(data.head())

# Use the .info() method to find out how many entries there are.
print(data.info())

# What is the average BasePay?
print(data['BasePay'].mean())

# What is the highest amount of OvertimePay in the dataset?
print(data['OvertimePay'].max())

# What is the job title of  JOSEPH DRISCOLL ? Note: Use all caps, otherwise you may get an answer that doesn't match up 
# (there is also a lowercase Joseph Driscoll).
print(data[data['EmployeeName'] == 'JOSEPH DRISCOLL']['JobTitle'])

# How much does JOSEPH DRISCOLL make (including benefits)?
print(data[data['EmployeeName'] == 'JOSEPH DRISCOLL']['TotalPay'])

# What is the name of highest paid person (including benefits)?
print(data[data['TotalPayBenefits'] == data['TotalPayBenefits'].max()]['EmployeeName'])

# What is the name of lowest paid person (including benefits)? Do you notice something strange about how much he or she is paid?
print(data[data['TotalPayBenefits'] == data['TotalPayBenefits'].min()][['EmployeeName','TotalPayBenefits']])
print(data[data['TotalPayBenefits'] == data['TotalPayBenefits'].min()])

# What was the average (mean) BasePay of all employees per year?
group_data = data.groupby('Year')
print(group_data['BasePay'].mean())

# How many unique job titles are there?
print(len(data['JobTitle'].unique()))

# What are the top 5 most common jobs?
print(data.groupby('JobTitle').size().sort_values(ascending=False).head(5))

# How many Job Titles were represented by only one person in 2013? (e.g. Job Titles with only one occurence in 2013?)
count = data[data['Year'] == 2013].groupby('JobTitle').size() == 1
print((count == 1).sum())

# How many people have the word Chief in their job title? (This is pretty tricky)
print(data['JobTitle'].str.contains('Chief|CHIEF', case=False).sum())
print(sum(data['JobTitle'].str.upper().str.contains('CHIEF')))

# Bonus: Is there a correlation between length of the Job Title string and Salary?
data['title_len'] = data['JobTitle'].apply(len)
print(data[['TotalPayBenefits', 'title_len']].corr())




# **** Ecommerce Purchase Exercises ****
# Import pandas and read in the Ecommerce Purchases csv file and set it to a DataFrame called ecom.
# import pandas as pd
table = pd.read_csv('Ecommerce Purchases')
print(table)

# Check the head of the DataFrame.
print(table.head(2))

# How many rows and columns are there?
print(table.info())

# What is the average Purchase Price?
print(table['Purchase Price'].mean())

# What were the highest and lowest purchase prices?
print(table[table['Purchase Price'] == table['Purchase Price'].max()]['Purchase Price'])
print(table[table['Purchase Price'] == table['Purchase Price'].min()]['Purchase Price'])

# How many people have English 'en' as their Language of choice on the website?
print(table.groupby('Language').size())

# How many people have the job title of "Lawyer" ?
print(table['Job'].str.contains('Lawyer').sum())

# How many people made the purchase during the AM and how many people made the purchase during PM ?
# Hint: Check out value_counts()
print(table.groupby('AM or PM').size())

# What are the 5 most common Job Titles?
print(table.groupby('Job').size().sort_values(ascending=False).head(5))
print(table['AM or PM'].value_counts().head(5))

# Someone made a purchase that came from Lot: "90 WT" , what was the Purchase Price for this transaction?
print(table[table['Lot'] == '90 WT']['Purchase Price'])

# What is the email of the person with the following Credit Card Number: 4926535242672853
print(table[table['Credit Card'] == 4926535242672853]['Email'])

# How many people have American Express as their Credit Card Provider *and* made a purchase above $95 ?
print(len(table[(table['CC Provider'] == 'American Express') & (table['Purchase Price'] > 95)]))

# Hard: How many people have a credit card that expires in 2025?
print((table['CC Exp Date'].str.split('/').str[1] == '25').sum())

year = table['CC Exp Date'].str.split('/')
qty = 0
for i in year:
    if i[1] == '25':
        qty += 1
    else:
        qty
print(qty)

# Hard: What are the top 5 most popular email providers/hosts (e.g. gmail.com, yahoo.com, etc...)
table['email_prov'] = table['Email'].str.split('@').str[1]
print(table.groupby('email_prov').size().sort_values(ascending=False).head(5))

