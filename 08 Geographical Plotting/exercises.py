import plotly.graph_objs as go 
from plotly.offline import init_notebook_mode,iplot


# Import pandas and read the csv file: 2014_World_Power_Consumption
import pandas as pd

df = pd.read_csv('2014_World_Power_Consumption')

# Check the head of the DataFrame.
print(df.head(3))


# Referencing the lecture notes, create a Choropleth Plot of the Power Consumption for Countries using the data and layout dictionary.

data = dict(type = 'choropleth',
            colorscale = 'Viridis',
            reversescale = True,
            locations = df['Country'],
            locationmode = 'country names',
            z = df['Power Consumption KWH'],
            text = df['Country'],
            colorbar = {'title':'Power Consumption KWH'})

layout = dict(title = '2014 Power Consumption KWH',
              geo = dict(showframe = False,
                         projection = {'type':'mercator'}))

choromap = go.Figure(data = [data],layout = layout)
choromap.show(renderer="browser")

# Import the 2012_Election_Data csv file using pandas.
df = pd.read_csv('2012_Election_Data')


# Check the head of the DataFrame.
print(df.head(2))


# Now create a plot that displays the Voting-Age Population (VAP) per state. If you later want to play around with other columns, 
# make sure you consider their data type. VAP has already been transformed to a float for you.

data = dict(type = 'choropleth',
            colorscale = 'Viridis',
            reversescale = True,
            locations = df['State Abv'],
            locationmode = 'USA-states',
            z = df['Voting-Age Population (VAP)'],
            text = df['State'],
            colorbar = {'title':'Voting-Age Population (VAP)'})

layout = dict(title = '2012 US Election Voting-Age Population',
              geo = dict(scope = 'usa',
                         showlakes = True,
                         lakecolor = 'rgb(85,173,240)'))

choromap = go.Figure(data = [data],layout = layout)
choromap.show(renderer="browser")