import chart_studio.plotly as py
import pandas as pd
import numpy as np
from plotly import __version__
import cufflinks as cf
import cufflinks.colors as cf_colors
import cufflinks.plotlytools as cf_plotlytools
import cufflinks.tools as cf_tools
from plotly.graph_objs import Figure

from plotly.offline import download_plotlyjs,init_notebook_mode,plot,iplot

init_notebook_mode(connected=True)

cf.go_offline()

# Cufflinks 0.17 writes colors as rgba(..., np.float64(1.0)).
# Plotly only accepts a plain number, so convert the alpha first.
_to_rgba = cf_colors.to_rgba

def to_rgba(color, alpha):
    if alpha is not None:
        alpha = float(alpha)
    return _to_rgba(color, alpha)

cf_colors.to_rgba = to_rgba
cf_plotlytools.to_rgba = to_rgba
cf_tools.to_rgba = to_rgba

# Data
df = pd.DataFrame(np.random.randn(100,4),columns='A B C D'.split())
print(df.head())

df2 = pd.DataFrame({'Category':['A', 'B', 'C'], 'Values':[32,43,50]})
print(df2)

df.iplot(asFigure=True).show(renderer="browser")

df.iplot(kind='scatter', x='A', y='B', mode='markers',asFigure=True).show(renderer="browser")

df2.iplot(kind='bar', x='Category', y='Values',asFigure=True).show(renderer="browser")

df.sum().iplot(kind='bar',asFigure=True).show(renderer="browser")

df.iplot(kind='box',asFigure=True).show(renderer="browser")

df3 = pd.DataFrame({'x':[1,2,3,4,5],'y':[10,20,30,20,10,],'z':[5,4,3,2,1]})
print(df3)

df3.iplot(kind='surface',colorscale='rdylbu',asFigure=True).show(renderer="browser")

df.iplot(kind='hist',asFigure=True).show(renderer="browser")

df[['A','B']].iplot(kind='spread',asFigure=True).show(renderer="browser")

df.iplot(kind='bubble', x='A', y='B', size='C',asFigure=True).show(renderer="browser")

Figure(df.scatter_matrix(asFigure=True)).show(renderer="browser")