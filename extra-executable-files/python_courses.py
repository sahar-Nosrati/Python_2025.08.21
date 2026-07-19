import sys
from datetime import datetime
import os
import matplotlib
import matplotlib.pyplot as plt
import numpy as np
# import camelcase
from scipy import stats

# xpoints = np.array([5,10,15,20,25])
# ypoints = np.array([0,10,15,20,25])
# # plt.plot(xpoints, ypoints, color = "#ab1465", linewidth = "2")
# plt.subplot(1,2 , 1)

# font1 = {'family':'serif','color':'blue','size':20}
# font2 = {'family':'serif','color':'darkred','size':15}


# plt.xlabel("Uv index")
# plt.ylabel("Time of day")
# plt.title("UV degree", fontdict= font1, loc="left")
# plt.grid(color="red", linestyle = "--")
# plt.plot(xpoints,ypoints)


# xpoints = np.array ([5,10,15,20,25])
# ypoints = np.array ([15,20,25,35,45])

# plt.subplot(1, 2, 2)

# plt.xlabel("Uv index")
# plt.ylabel("Time of day")
# plt.title("UV degree", fontdict= font1, loc="left")
# plt.grid(color="red", linestyle = "--")
# plt.plot(xpoints,ypoints)

# plt.suptitle("Annual UV index")
# plt.show()


# xpoints = np.array([0,5,10,15,20])
# ypoints = np.array([20,30,40,50,60])
# plt.scatter(xpoints, ypoints)


# xpoints = np.array(["a","b","c","d","e","f","g","h","i","j","k","l","m"])
# ypoints = np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
# colors = np.array([100, 110, 120, 130, 140, 145, 150, 155, 160, 170, 180, 190, 200])
# # sizes = np.array([20, 5, 120, 80, 90, 100, 50, 500, 200, 60, 120, 10, 90])
# # plt.scatter(xpoints, ypoints, color="#83e118")
# plt.bar(xpoints, ypoints, color = "#65ddaa", width=0.1)
# # plt.colorbar()

# plt.show()

# random_numbers= np.random.normal(170, 10, 250)
# plt.hist(random_numbers)

# plt.show()

# ypoints = np.array([25, 25, 25, 25])
# mylabeles = ["pineapple", "peach", "cherry", "nectarin"]
# # myexplod = [0.5, 0, 0, 0.5]
# colors = ["hotpink", "#65ddaa", "#f41717", "#8b65dd" ]
# plt.pie(ypoints, labels= mylabeles, startangle=100, shadow=True, colors=colors)
# plt.legend(title = "Fruits")

# plt.show()

# speed = [99,86,87,88,111,86,103,87,94,78,77,85,86]

# mean_value = np.mean(speed)
# median_value = np.median(speed)
# std_value = np.std(speed)
# variance_value = np.var(speed)

# print(mean_value)
# print(median_value)
# print(std_value)
# print(variance_value)




# x = np.random.normal(5.0, 1.0, 1000)
# plt.hist(x, 100)
# plt.show()

# age_axis = [5,7,8,7,2,17,2,9,4,11,12,9,6]
# speed_axis = [99,86,87,88,111,86,103,87,94,78,77,85,86]

# plt.scatter(age_axis, speed_axis)
# plt.show()


# age_axis = [5,7,8,7,2,17,2,9,4,11,12,9,6]
# speed_axis = [99,86,87,88,111,86,103,87,94,78,77,85,86]

# slop, intercept, r, p, std_err = stats.linregress(age_axis, speed_axis)

# def myfunction (age_axis):
#   return slop*age_axis + intercept


# mymodel = list(map(myfunction, age_axis))



# plt.scatter(age_axis, speed_axis)
# plt.plot(age_axis, mymodel)
# plt.show()
# print(r)



# day_hours = [1,2,3,5,6,7,8,9,10,12,13,14,15,16,18,19,21,22]
# speed = [100,90,80,60,60,55,60,65,70,70,75,76,78,79,90,99,99,100]


# my_model = np.poly1d(np.polyfit(day_hours, speed, 3))
# my_line = np.linspace(1, 22, 100)


# plt.scatter(day_hours, speed)
# plt.plot(my_line, my_model(my_line))
# plt.show()


int_number = 9 
float_number = 10.5
complex_number = 6 + 7j

convert_int_float = float(int_number)
convert_float_int = int(float_number)
# convert_complex_int = int(complex_number)


fruits = ["🍍", "🍒", "🍑"]

print(id(convert_float_int))
print(id(convert_int_float))
print(id(fruits))
