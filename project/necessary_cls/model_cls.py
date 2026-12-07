


from sklearn.linear_model import LinearRegression
from sklearn.svm import SVR
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

model_dic = {
    "LinearRegression":LinearRegression,
    "SVR":SVR,
    "DecisionTreeRegressor":DecisionTreeRegressor,
    "RandomForestRegressor":RandomForestRegressor
}