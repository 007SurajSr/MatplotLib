#plt.scatter(x,y, color= 'color_name', marker='marker style', label= 'label name')

import matplotlib.pyplot as plt


#scatter plot

plt.scatter([1,2,3], [50,55,60], color= 'Red', marker = '^', label = 'Class A') #g1
plt.scatter([1,2,3], [45,50,55], color= 'Green', marker = 'o', label = 'Class B') #g2


plt.xlabel('Hours Studied')
plt.ylabel('Exams Scores')
plt.title('Comparison of two Classes')
plt.legend()
plt.grid(True)
plt.show()


