import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"\Users\91626\Downloads\customer_churn.csv")

print(df.head())

df.info()
 
# replacing blanks with 0 as tenure is 0 and no total charges are recorded

df["TotalCharges"] = df["TotalCharges"].replace(" ","0")
df["TotalCharges"] = df["TotalCharges"].astype("float")
df.info()

print(df.isnull().sum().sum())
print(df.describe())
print(df["customerID"].duplicated().sum())

# coverted 0 and 1 values of senior citizen to yes/no to make it easier to understand

def conv(value):
    if value == 1:
        return "yes"
    else:
        return "no"

df["SeniorCitizen"] = df["SeniorCitizen"].apply(conv)
print(df.head())

ax = sns.countplot(x="Churn", data=df)

ax.bar_label(ax.containers[0])
plt.title("Count of cutomer by Churn")
print(plt.show())

plt.figure(figsize = (3,4))
gb = df.groupby("Churn").agg({"Churn":"count"})
plt.pie(gb["Churn"],labels= gb.index,autopct="%1.2f%%")
plt.title("percentage of Churned Customers ")
print(plt.show())
# from the given piechart we can coclude that 26.54% of our cutomer are churned out
# now lets explore the resion behind it 

plt.Figure(figsize = (4,4))
sns.countplot(x = "gender",data = df,hue = "Churn")
plt.title("Churn by Gender")
print(plt.show())



plt.Figure(figsize = (4,4))
sns.countplot(x = "SeniorCitizen",data = df,hue = "Churn")
plt.title("Churn by SeniorCitizen")
print(plt.show())


# Calculate the percentages
total_counts = df.groupby('SeniorCitizen')['Churn'].value_counts(normalize=True).unstack() * 100

# Plot
fig, ax = plt.subplots(figsize=(6, 6)) # Adjust figsize for better visualization

# Plot the bars
total_counts.plot(kind='bar', stacked=True, ax=ax, color=['#1f77b4', '#ff7f0e']) # Custom

# Add percentage labels on the bars
for p in ax.patches:
    width, height = p.get_width(), p.get_height()
    x, y = p.get_xy()
    ax.text(x + width / 2, y + height / 2, f'{height:.1f}%', ha='center', va='center')

plt.title('Churn by Senior Citizen (Stacked Bar Chart)')
plt.xlabel('SeniorCitizen')
plt.ylabel('Percentage (%)')
plt.xticks(rotation=0)
plt.legend(title='Churn', loc='upper right') # Customize legend location

plt.show()

plt.Figure(figsize = (4,4))
ax = sns.countplot(x = "SeniorCitizen",data = df)
ax.bar_label(ax.containers[0])
plt.title("Count of Customer by Senior Citizen")
print(plt.show())

#comparitive a greater percentage of people in senior citizen category have churned

# Calculate the percentages
total_counts = df.groupby('SeniorCitizen')['Churn'].value_counts(normalize=True).unstack() * 100

# Plot
fig, ax = plt.subplots(figsize=(6, 6)) # Adjust figsize for better visualization

# Plot the bars
total_counts.plot(kind='bar', stacked=True, ax=ax, color=['#1f77b4', '#ff7f0e']) # Custom

# Add percentage labels on the bars
for p in ax.patches:
    width, height = p.get_width(), p.get_height()
    x, y = p.get_xy()
    ax.text(x + width / 2, y + height / 2, f'{height:.1f}%', ha='center', va='center')

plt.title('Churn by Senior Citizen (Stacked Bar Chart)')
plt.xlabel('SeniorCitizen')
plt.ylabel('Percentage (%)')
plt.xticks(rotation=0)
plt.legend(title='Churn', loc='upper right') # Customize legend location

plt.show()

plt.figure(figsize=(9,4))
sns.histplot(x = "tenure",data = df,bins = 72,hue = "Churn")
plt.show()
# people who have used our services for a long time have stayed and people who have used our service #1 or 2 month have churned

plt.Figure(figsize = (4,4))
ax = sns.countplot(x = "Contract",data = df,hue = "Churn")
ax.bar_label(ax.containers[0])
plt.title("Count of Customer by Contract ")
print(plt.show())
# people who have month contract are likely to churn then from those who have 1 or 2 years or contract

df.columns.values

# List of columns for which we want to create count plots
columns = ['PhoneService', 'MultipleLines', 'InternetService', 'OnlineSecurity',
           'OnlineBackup', 'DeviceProtection', 'TechSupport', 'StreamingTV', 'StreamingMovies']

# Number of columns for the subplot grid (you can change this)
n_cols = 3
n_rows = (len(columns) + n_cols - 1) // n_cols  # Calculate number of rows needed

# Create subplots
fig, axes = plt.subplots(n_rows, n_cols, figsize=(15, n_rows * 4))  # Adjust figsize as needed

# Flatten the axes array for easy iteration (handles both 1D and 2D arrays)
axes = axes.flatten()

# Iterate over columns and plot count plots
for i, col in enumerate(columns):
    sns.countplot(x=col, data=df, ax=axes[i], hue = df["Churn"])
    axes[i].set_title(f'Count Plot of {col}')
    axes[i].set_xlabel(col)
    axes[i].set_ylabel('Count')

# Remove empty subplots (if any)
for j in range(i + 1, len(axes)):
    fig.delaxes(axes[j])

plt.tight_layout()
plt.show()
# the majority of customer who do not churn tend to have services like phoneservice,internetservice (particularly DSL),
# and onlinesecurity enabled.
#for services like onlinebakeup,techsupport,and streamingTV,churn rates are noticeably higher when 
# these service are not used or are unaavilable

plt.Figure(figsize = (6,4))
ax = sns.countplot(x = "PaymentMethod",data = df,hue = "Churn")
ax.bar_label(ax.containers[0])
ax.bar_label(ax.containers[1])
plt.title("Count of Customer by Payment Method")
plt.xticks(rotation = 45)
print(plt.show())
# customer is likely to churn when he is using electronic check as a payment method





