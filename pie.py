#plt.plot(values, labels = label_list, color= color_list, autopct = %1.1f%%)
import matplotlib.pyplot as plt

regions = ['North', 'South', 'East' , 'West']
revenue = [3000, 2000, 1500, 1000]

plt.pie(revenue, labels = regions, autopct = '%1.1f%%', colors = ['Gold', 'Skyblue' , 'Lightgreen', 'Coral'] )
plt.title('Revenue Contribution By region')
plt.show()