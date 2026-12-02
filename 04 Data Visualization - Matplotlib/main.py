from matplotlib.lines import lineStyles
import matplotlib.pyplot as plt

import numpy as np


# Matplotlib part1

x = np.linspace(0,5,11)
y = x ** 2

print(x)
print(y)

# Function method
plt.plot(x,y, 'r-')
plt.xlabel('X Label')
plt.ylabel('Y Label')
plt.title('Title')
# plt.show()

plt.figure()
plt.subplot(1,2,1)
plt.plot(x,y, 'r')
# plt.show()

plt.subplot(1,2,2)
plt.plot(y,x, 'b')
# plt.show()


#OOM
fig = plt.figure()

axes = fig.add_axes([0.1,0.1,0.8,0.8])
axes.plot(x,y)
axes.set_xlabel('X Label')
axes.set_ylabel('Y Label')
axes.set_title('Set Title')
# plt.show()

fig= plt.figure()

axes1 = fig.add_axes([0.1,0.1,0.8,0.8])
axes2 = fig.add_axes([0.2,0.5,0.4,0.3])

axes1.plot(x,y)
axes1.set_title('Larger Plot')

axes2.plot(y,x)
axes2.set_title('Smaller Plot')
# plt.show()




# Matplotlib part2

# fig,axes = plt.subplots(nrows=3,ncols=3)
# axes[0].plot(x,y)
# plt.tight_layout()
# plt.show()

fig,axes = plt.subplots(nrows=1,ncols=2)

# for current_ax in axes:
#     current_ax.plot(x,y)

axes[0].plot(x,y)
axes[0].set_title('First Plot')

axes[1].plot(y,x)
axes[1].set_title('Second PLot')
# plt.show()


# Figure Size and DPI

fig = plt.figure(figsize=(8,2))

ax = fig.add_axes([0,0,1,1])
ax.plot(x,y)
plt.tight_layout()


fig,axes = plt.subplots(nrows=2,ncols=1,figsize=(8,2))
axes[0].plot(x,y)
axes[1].plot(y,x)
plt.tight_layout()
# plt.show()

# export

fig = plt.figure()

ax = fig.add_axes([0.1,0.1,0.8,0.8])
ax.plot(x,x**2, label='X Squared')
ax.plot(x,x**3, label='X Cube')

ax.legend(loc=0)
plt.tight_layout()

# plt.show()
# fig.savefig('my_pic.png',dpi=200)                               # save teh chart (.png, .jpg, ...)




# Matplotlib part3

# setting colors
fig = plt.figure()

ax = fig.add_axes([0.1,0.1,0.8,0.8])

ax.plot(x,y,color='purple')                                      # accept RGB Hex Code - colors
# plt.show()

# line width
fig = plt.figure()

ax = fig.add_axes([0.1,0.1,0.8,0.8])

ax.plot(x,y,color='grey',lw=3,alpha=0.2)                                      # accept RGB Hex Code - colors | alpha is the transparency
# plt.show()

# line style
fig = plt.figure()

ax = fig.add_axes([0.1,0.1,0.8,0.8])

ax.plot(x,y,color='red',lw=3,ls='--')                                         # '-.' '..' '-'
# plt.show()

# Markers
fig = plt.figure()

ax = fig.add_axes([0.1,0.1,0.8,0.8])

ax.plot(x,y,color='blue',lw=2,ls='-',marker='o',markersize=10,
        markerfacecolor='yellow',markeredgewidth=3,markeredgecolor='red')      # '+' '1' 
# plt.show()

# Control over axis apperance
# Plot range

fig = plt.figure()

ax = fig.add_axes([0.1,0.1,0.8,0.8])

ax.plot(x,y,color='blue',lw=2,ls='--')

ax.set_xlim([0,1])                                                              # xlim - axes X limit, then select the tange
ax.set_ylim([0,2])
# plt.show()

# Special Plot Types

from random import sample

data = sample(range(1, 1000),100)
plt.figure()
plt.hist(data)
plt.show()