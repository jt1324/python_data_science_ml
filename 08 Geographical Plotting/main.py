# Choropleth Maps - Part 1 - USA

import chart_studio.plotly as py
import plotly.graph_objs as go 
from plotly.offline import download_plotlyjs, init_notebook_mode, plot, iplot
import pandas as pd

# Creating data
data = dict(type = 'choropleth',
            locations = ['AZ','CA','NY'],
            locationmode = 'USA-states',
            colorscale= 'Portland',
            text= ['text1','text2','text3'],
            z=[1.0,2.0,3.0],
            colorbar = {'title':'Colorbar Title'})

layout = dict(geo = {'scope':'usa'})

choromap = go.Figure(data = [data],layout=layout)
choromap.show(renderer="browser")


# Import data
df = pd.read_csv('2011_US_AGRI_Exports')
print(df.head(6))

data = dict(type='choropleth',
                    colorscale = 'YlOrRd',
                    locations = df['code'],
                    locationmode = 'USA-states',
                    z = df['total exports'],
                    text = df['text'],
                    marker = dict(line = dict(color = 'rgb(255,255,255)',width=2)),
                    colorbar = {'title':'Millions USD'})

layout = dict(title = '2011 US Agriculture Exports by State',
        geo = dict(scope='usa',showlakes = True,lakecolor='rgb(85,173,240)'))

choromap2 = go.Figure(data = [data],layout = layout)
choromap2.show(renderer="browser")



# Choropleth Maps - Part 2 - Global

df = pd.read_csv('2014_World_GDP')
print(df.head(4))

data = dict(type = 'choropleth',
                    locations = df['CODE'],
                    z = df['GDP (BILLIONS)'],
                    text = df['COUNTRY'],
                    colorbar = {'title':'GDP in Billions USD'})

layout = dict(title = '2014 Global GDP',
        geo = dict(
            showframe = False,
            projection = {'type':'mercator'}))

choromap3 = go.Figure(data=[data],layout=layout)
choromap3.show(renderer="browser")