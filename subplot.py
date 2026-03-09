#plt.subplot(nros, ncols, index)

import matplotlib.pyplot as plt
 
# x = [1,2,3,4]
# y = [10,20,15,25]

# plt.subplot(1,2,1) #1 Row, 2Column, 1st subplot
# plt.plot(x,y)
# plt.title('Line chart')

# plt.subplot(1,2,2) #1row, 2column, 2nd subplot
# plt.bar(x,y)
# plt.title('Bar chart')

# plt.tight_layout()

# plt.show()


#fig, ax = plt.subplots(nros,ncols, figsize=(width height))

fig, ax = plt.subplots(1,2, figsize = (10,5))

x = [1,2,3,4]
y = [10,20,15,25]

ax[0].plot(x,y, color = 'violet')
ax[0].set_title('Line plot')

ax[1].bar(x,y, color = 'green')
ax[1].set_title('Bar chart')

fig.suptitle("Comparison of Line and Bar chat")

plt.tight_layout()
plt.show()

 