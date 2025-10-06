"""## Create Dataframe"""

#creating dataframe
import pandas as pd

data = {'Name': ['Alice', 'Bob', 'Charlie'],
        'Age': [25, 30, 35]}

df = pd.DataFrame(data)
print(df)

# Select the 'Name' column
names = df['Name']
print(names)

# Select individuals older than 28
filtered_data = df[df['Age'] > 28]
print(filtered_data)

# Select age of individuals older than 28
filtered_data = df[df['Age'] > 28]
print(filtered_data['Age'])

"""## **IMPORTING DATA FROM URL**"""

#Import data from URL
import pandas as pd
# Webpage URL
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data"

# Define the column names
#col_names = ["sepal_length_in_cm", "sepal_width_in_cm", "petal_length_in_cm",  "petal_width_in_cm", "class"]

# Read data from URL
iris_data = pd.read_csv(url) #, names=col_names)

#head shows first x rows of the dataset. Default value is 5. Number into insert ()
print(iris_data.head())

#Import data from URL
import pandas as pd
# Webpage URL
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data"

# Define the column names
col_names = ["sepal_length_in_cm", "sepal_width_in_cm", "petal_length_in_cm",  "petal_width_in_cm", "class"]

# Read data from URL
iris_data = pd.read_csv(url, names=col_names)

# x is for number of rows showed
x = 10
iris_data.head(x)

"""## IMPORT DATA FROM EXCEL"""

import pandas as pd
df = pd.read_excel('path to your file.xlsx')

"""## IMPORT DATA FROM CSV & DATA RECON"""

import pandas as pd
# Import data from a CSV file I have the CSV file on the drive.
#If you have local data on your PC copy the path from properties by alt + enter (properties by right click)
df = pd.read_csv('/content/sample_data/california_housing_test.csv')

# Display the first 5 rows
df.head()

# Display the last 5 rows
df.tail()

# Display the random x (7) rows
df.sample(7)

# Display number of rows and collumns
df.shape

#Correlation matrix
df.corr()

df.memory_usage()

df.info()

#Import data from URL
import pandas as pd
# Webpage URL
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data"

# Define the column names
col_names = ["sepal_length_in_cm", "sepal_width_in_cm", "petal_length_in_cm",  "petal_width_in_cm", "class"]

# Read data from URL
iris_data = pd.read_csv(url, names=col_names)

iris_data.info()

"""Show specific units"""

df.iloc[0]
df.iloc[5]
df.iloc[0:10]

df[["longitude", "latitude"]]

"""Rewrite datatype"""

df["longitude"].astype(int)

"""Round"""

df.round(1)

df.dropna()  # Remove rows with missing values
df.fillna(0)  # Replace missing values with zeros

import pandas as pd
# Import data from a CSV file I have the CSV file on the drive.
df = pd.read_csv('/content/sample_data/california_housing_test.csv')
# Data transformation
df['longitude'] = df['longitude'].apply(lambda x: x * 1.2)
print(df)

"""Transform with lambda function"""

df['longitude'] = df['longitude'].apply(lambda x: x * 1.2)
print(df)

import pandas as pd
# Import data from a CSV file I have the CSV file on the drive.
df = pd.read_csv('/content/sample_data/california_housing_test.csv')

df.groupby("housing_median_age").agg({"longitude": "count"})
#df.groupby("housing_median_age").agg({"longitude": "mean"})
df.groupby("housing_median_age").agg({"median_house_value": "sum"})

#describtion statistics
df.describe()
summary_stats = df.describe()

df.sort_values("housing_median_age", ascending=False)  # Sorts the data in descending order

pd.pivot_table(df, values="housing_median_age", index="total_rooms", columns="total_bedrooms", aggfunc="sum") #count, average, mean, median, sum...

#Make rolling average
rolling_avg = df["longitude"].rolling(window=5).mean()
rolling_avg

#Make crosstable
pd.crosstab(df["households"], df["housing_median_age"])

"""## OUTLINERS"""

Q1 = df["total_rooms"].quantile(0.25)
Q3 = df["total_rooms"].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outliers = df[(df["total_rooms"] < lower_bound) | (df["total_rooms"] > upper_bound)]
outliers

import pandas as pd

df = pd.read_csv('/content/sample_data/california_housing_test.csv')
pd.plotting.bootstrap_plot(df['longitude'], size = 20, samples = 150)

pd.plotting.scatter_matrix(df)

pd.plotting.radviz(df[['longitude', 'latitude', 'housing_median_age', 'households', 'total_bedrooms','median_house_value']], 'median_house_value')

import pandas as pd

df = pd.read_csv('/content/train.csv')

pd.plotting.radviz(df[['SibSp', 'Parch', 'Pclass', 'Age', 'Fare','Survived']], 'Survived', color =['blue', 'red'])
