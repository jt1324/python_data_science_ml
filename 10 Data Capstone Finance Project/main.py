# ***************** IMPORT DATA VIA API ********************
import datetime
import yfinance as yf

start = datetime.datetime(2006, 1, 1)
end = datetime.datetime(2016, 1, 1)

# Bank of America, CitiGroup, Goldman Sachs, JPMorgan Chase, Morgan Stanley, Wells Fargo
BAC = yf.download('BAC', start=start, end=end, auto_adjust=False, progress=False, multi_level_index=False)
C = yf.download('C', start=start, end=end, auto_adjust=False, progress=False, multi_level_index=False)
GS = yf.download('GS', start=start, end=end, auto_adjust=False, progress=False, multi_level_index=False)
JPM = yf.download('JPM', start=start, end=end, auto_adjust=False, progress=False, multi_level_index=False)
MS = yf.download('MS', start=start, end=end, auto_adjust=False, progress=False, multi_level_index=False)
WFC = yf.download('WFC', start=start, end=end, auto_adjust=False, progress=False, multi_level_index=False)

print(BAC.head())
print(BAC.info())



# ***************** IMPORT DATA VIA FILE ********************

from pandas_datareader import data, wb
import pandas as pd
import numpy as np
import pandas.core.indexes.frozen as frozen

class FrozenNDArray(np.ndarray):
    pass

frozen.FrozenNDArray = FrozenNDArray

df = pd.read_pickle('all_banks')
print(df.head(5))
print(df.info())


# 1 - Create a list of the ticker symbols (as strings) in alphabetical order. Call this list: tickers


# 2 - Use pd.concat to concatenate the bank dataframes together to a single data frame called bank_stocks. 
# Set the keys argument equal to the tickers list. Also pay attention to what axis you concatenate on.


# 3 - Set the column name levels (this is filled out for you):


# 4 - Check the head of the bank_stocks dataframe.


# 5 
'''
Let's explore the data a bit! Before continuing, I encourage you to check out the documentation on 
[Multi-Level Indexing](http://pandas.pydata.org/pandas-docs/stable/advanced.html) and [Using .xs]
(http://pandas.pydata.org/pandas-docs/stable/generated/pandas.DataFrame.xs.html).
Reference the solutions if you can not figure out how to use .xs(), since that will be a major part of this project.
'''
# What is the max Close price for each bank's stock throughout the time period?


# 6 - Create a new empty DataFrame called returns. This dataframe will contain the returns for each bank's stock. returns are typically defined by:


# 7 - We can use pandas pct_change() method on the Close column to create a column representing this return value. 
# Create a for loop that goes and for each Bank Stock Ticker creates this returns column and set's it as a column in the returns DataFrame.


# 8 - Create a pairplot using seaborn of the returns dataframe. What stock stands out to you? Can you figure out why?


# 9 - Using this returns DataFrame, figure out on what dates each bank stock had the best and worst single day returns. 
# You should notice that 4 of the banks share the same day for the worst drop, did anything significant happen that day?


# 10 - You should have noticed that Citigroup's largest drop and biggest gain were very close to one another, 
# did anythign significant happen in that time frame?


# 11 - Take a look at the standard deviation of the returns, which stock would you classify as the riskiest over the entire time period? 
# Which would you classify as the riskiest for the year 2015?


# 12 - Create a distplot using seaborn of the 2015 returns for Morgan Stanley


# 13 - Create a distplot using seaborn of the 2008 returns for CitiGroup


'''
A lot of this project will focus on visualizations. 
Feel free to use any of your preferred visualization libraries to try to recreate the described plots below, seaborn, 
matplotlib, plotly and cufflinks, or just pandas.
'''
import matplotlib.pyplot as plt
import seaborn as sns
sns.set_style('whitegrid')


# Optional Plotly Method Imports
import plotly
import cufflinks as cf
cf.go_offline()

# 14 - Create a line plot showing Close price for each bank for the entire index of time. (Hint: Try using a for loop, or use [.xs]
# (http://pandas.pydata.org/pandas-docs/stable/generated/pandas.DataFrame.xs.html) to get a cross section of the data.)


# Let's analyze the moving averages for these stocks in the year 2008.
# 15 - Plot the rolling 30 day average against the Close Price for Bank Of America's stock for the year 2008


# 16 - Create a heatmap of the correlation between the stocks Close Price.


# 17 - Optional: Use seaborn's clustermap to cluster the correlations together:

'''
PART2
In this second part of the project we will rely on the cufflinks library to create some Technical Analysis plots. 
This part of the project is experimental due to its heavy reliance on the cuffinks project, so feel free to skip it if any 
functionality is broken in the future.
'''
# 18 - Use .iplot(kind='candle) to create a candle plot of Bank of America's stock from Jan 1st 2015 to Jan 1st 2016.


# 19 - Use .ta_plot(study='sma') to create a Simple Moving Averages plot of Morgan Stanley for the year 2015.


# 20 - Use .ta_plot(study='boll') to create a Bollinger Band Plot for Bank of America for the year 2015.