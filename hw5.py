import matplotlib.pyplot as plt
import pandas as pd
import sys
import numpy as np
# data = pd.read_csv('history.csv')
# data
if __name__=="__main__":

    # Question 2
    fileName = sys.argv[1]
    data = pd.read_csv(fileName)
    plt.figure(figsize=(10,6))
    plt.plot(data['year'], data['days'])
    plt.xlabel('Year') 
    plt.ylabel('Number of Frozen Days')  
    plt.xticks(data['year']) 
    plt.savefig("plot.jpg")

    # Question 3
    # Q3a
    X = pd.DataFrame({'intercept': 1, 'year': data['year']}).values
    X = X.astype(np.int64)
    print("Q3a:")
    print(X) 

    # Q3b
    Y = data['days'].values
    Y = Y.astype(np.int64)
    print("Q3b:")
    print(Y)

    # Q3c
    XT = np.transpose(X)
    Z = np.dot(XT, X)
    print("Q3c:")
    print(Z)

    # Q3d
    I = np.linalg.inv(Z)
    print("Q3d:")
    print(I)

    # Q3e
    PI = np.dot(I,XT)
    print("Q3e:")
    print(PI)

    # Q3f
    hat_beta = np.dot(PI, Y)
    print("Q3f:")
    print(hat_beta)

    # Q4
    x_test = 2022
    y_test = hat_beta[0] + hat_beta[1]*x_test
    print("Q4: " + str(y_test))

    # Q5a and Q5b
    if hat_beta[1] > 0: 
        print("Q5a: >")
        print("Q5b: The positive sign indicates a positive slope, it means for Mendota ice, the number of frozen days will increase as the years progress")
    elif hat_beta[1] < 0:
        print("Q5a: <")
        print("Q5b: The negative sign indicates a negative slope, it means for Mendota ice, the number of frozen days will decrease as the years progress")
    else:
        print("Q5a: =")
        print("Q5b: The equal sign indicates a zero slope, it means for Mendota ice, the number of frozen days will remain the same as the years progress")

    # Q6
    x_star = (0-hat_beta[0])/hat_beta[1]
    print("Q6a: " + str(x_star))
    print("Q6b: This is a compelling prediction because the model has a negative slope, which means the number of frozen days will decrease, and as years progress, there will be no ice in the end. ")
        


