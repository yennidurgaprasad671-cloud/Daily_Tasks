# Equation 1 7a+3b+4c+9d


#Code to generate a trianing data set 
from random import randint

train_set_limit = 1000
train_set_count = 100

train_input  =list()
train_output =list()

# generate random integers for a,b and c values
for _  in range(train_set_count):
    a=randint(0,train_set_limit)
    b=randint(0,train_set_limit)
    c=randint(0,train_set_limit)
    d=randint(0,train_set_limit)
    op =7*a+3*b+4*c+9*d
    train_input.append([a,b,c,d])
    train_output.append(op)

#Train linear rigression model
from sklearn.linear_model import LinearRegression
predictor = LinearRegression(n_jobs = -1)
predictor.fit(X=train_input,y=train_output)

#Test our Model

x_test=[[10,20,30,40]]
outcome = predictor.predict(X=x_test)
coefficients =predictor.coef_

print('Outcome : {}\nCoefficients : {}'.format(outcome, coefficients))

