"""craeting synthetic a linear synthetic data to run linear regression models"""
import numpy as np
import matplotlib.pyplot as plt
X = 2*np.random.rand(100,1)
Y = 3*X-4+np.random.rand(100,1) #creating corresponding X values for randomly generated X values
plt.scatter(X,Y)
plt.title("Sample linear data")
plt.show()