import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import pearsonr

sns.set_style('whitegrid')
titanic = sns.load_dataset('titanic')
print(titanic.head())


# Recreate the plots below using the titanic dataframe. 
# There are very few hints since most of the plots can be done with just one or two lines of code and a hint would basically give away the solution. 
# Keep careful attention to the x and y labels for hints.

# Note! In order to not lose the plot image, make sure you don't code in the cell that is directly above the plot, 
# there is an extra cell above that one which won't overwrite that plot!


# Exercise 1

g = sns.jointplot(x='fare', y='age', data=titanic)
clean = titanic[['fare', 'age']].dropna()
r, p = pearsonr(clean['fare'], clean['age'])
g.ax_joint.text(
    0.5, 0.95,
    f'pearsonr = {r:.3f}; p = {p:.2f}',
    transform=g.ax_joint.transAxes,
    ha='center',
    va='top',
)
plt.show()


# Exercise 2

sns.distplot(titanic['fare'], kde=False, color='red', bins=30)
plt.show()


# Exercise 3

sns.boxplot(
    x='class', y='age', data=titanic,
    hue='class', palette='rainbow', legend=False,
    flierprops=dict(marker='d', markerfacecolor='black', markeredgecolor='black'),
)
plt.show()


# Exercise 4

sns.swarmplot(x='class', y='age', data=titanic, hue='class', palette='Set2', legend=False)
plt.show()


# Exercise 5

sns.countplot(x='sex', data=titanic, hue='sex', palette='deep', legend=False)
plt.show()


# Exercise 6

sns.heatmap(titanic.corr(numeric_only=True), cmap='coolwarm')
plt.title('titanic.corr()')
plt.show()


# Exercise 7

g = sns.FacetGrid(titanic, col='sex')
g.map(plt.hist, 'age')
plt.show()