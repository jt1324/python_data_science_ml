# Seaborn
import seaborn as sns
import matplotlib.pyplot as plt

# Distribution plots

tips = sns.load_dataset('tips')
print(tips.head())

sns.displot(tips['total_bill'], kde=True, stat='density', bins=40)
# plt.show()


# Joint plot
sns.jointplot(x='total_bill',y='tip',data=tips)              # other type of charts. Add after tips with ',' then kind = 'reg' | 'kde' | 'hex'
# plt.show()


# Pair plot
sns.pairplot(tips, hue='sex')                               # hue breaks the charts by a non numerical column
sns.pairplot(tips, hue='sex',palette='coolwarm')                                
plt.show()


# Rug plot
sns.rugplot(tips['total_bill'])
plt.show()

# kdeplot

# Don't worry about understanding this code!
# It's just for the diagram below
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

#Create dataset
dataset = np.random.randn(25)

# Create another rugplot
sns.rugplot(dataset);

# Set up the x-axis for the plot
x_min = dataset.min() - 2
x_max = dataset.max() + 2

# 100 equally spaced points from x_min to x_max
x_axis = np.linspace(x_min,x_max,100)

# Set up the bandwidth, for info on this:
url = 'http://en.wikipedia.org/wiki/Kernel_density_estimation#Practical_estimation_of_the_bandwidth'

bandwidth = ((4*dataset.std()**5)/(3*len(dataset)))**.2


# Create an empty kernel list
kernel_list = []

# Plot each basis function
for data_point in dataset:
    
    # Create a kernel for each point and append to list
    kernel = stats.norm(data_point,bandwidth).pdf(x_axis)
    kernel_list.append(kernel)
    
    #Scale for plotting
    kernel = kernel / kernel.max()
    kernel = kernel * .4
    plt.plot(x_axis,kernel,color = 'grey',alpha=0.5)

plt.ylim(0,1)
plt.show()

# To get the kde plot we can sum these basis functions.

# Plot the sum of the basis function
sum_of_kde = np.sum(kernel_list,axis=0)

# Plot figure
fig = plt.plot(x_axis,sum_of_kde,color='indianred')

# Add the initial rugplot
sns.rugplot(dataset,c = 'indianred')

# Get rid of y-tick marks
plt.yticks([])

# Set title
plt.suptitle("Sum of the Basis Functions")
plt.show()




# Categorical Plots

# Bar plot
sns.barplot(x='sex',y='total_bill',data=tips,estimator=np.std)
plt.show()


# Count plot
sns.countplot(x='sex',data=tips)
plt.show()

# Box plot
sns.boxplot(x='day',y='total_bill', data=tips,hue='smoker')         # hue breaks the chart by other criteria
plt.show()

# Violin plot
sns.violinplot(x='day',y='total_bill', data=tips,hue='sex',split=True)
plt.show()

# Strip plot
sns.stripplot(x='day',y='total_bill',data=tips,jitter=True,hue='sex',dodge=True)
plt.show()

# Swarm plot
sns.swarmplot(x='day',y='total_bill',data=tips)
plt.show()

# Factor plot (cat plot)
sns.catplot(x='day',y='total_bill',data=tips,kind='bar')
plt.show()




# Matrix plots

flights = sns.load_dataset('flights')

# Heatmap
tc = tips.corr(numeric_only=True)
sns.heatmap(tc,annot=True)
plt.show()

fp = flights.pivot_table(index='month',columns='year',values='passengers')
sns.heatmap(fp)
plt.show()

# Clustermap
sns.clustermap(fp)
plt.show()




# Grids

iris = sns.load_dataset('iris')

# Pair Grid
g = sns.PairGrid(iris)

g.map_diag(sns.displot)
g.map_upper(plt.scatter)
g.map_lower(sns.kdeplot)
plt.show()

# Facet Grid
g = sns.FacetGrid(data=tips,col='time',row='smoker')
g.map(plt.scatter,'total_bill','tip')
plt.show()




# Regression Plots

# lm plot
sns.lmplot(x='total_bill',y='tip', data=tips, hue='sex',markers=['o','v'],scatter_kws={'s':50})
plt.show()




# Style and color

sns.set_style('ticks')
sns.countplot(x='sex',data=tips)
sns.despine(left=True,bottom=True)
plt.show()

sns.lmplot(x='total_bill',y='tip', data=tips, hue='sex',palette='inferno')
plt.show()