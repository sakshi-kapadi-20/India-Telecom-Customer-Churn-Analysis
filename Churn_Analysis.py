print("India Telecom Customer Churn Analysis")
total_customers=2026
churned_customers=314
retained_customers=1712

print("Total Customers:",total_customers)
print("Churned Customers:",churned_customers)
print("Retained Customers:",retained_customers)

churn_rate=(churned_customers/total_customers)*100
print("Churn Rate:",round(churn_rate,2),"%")


import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 
import seaborn as sns 
df=pd.read_csv("India_Telecom_Customer_Churn_Practice.csv")
print(df.head())

print("Dataset Shape:",df.shape)
print("\nColumn Names:")
print(df.columns)
print("\nDataset Information:")
df.info()

print("\n Statistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

missing_data = df[df["InternetService"].isnull()]
print("Missing Records:",len(missing_data))
print(missing_data[["CustomerID","PlanType","Churn"]].head(10))

df["InternetService"] =df["InternetService"].fillna("Not Specified")

print("Missing Values After Cleaning:")
print(df.isnull().sum())

print("\nUpdated Internet Service Values:")
print(df["InternetService"].value_counts())

print("Duplicate Records:",df.duplicated().sum())

print("Column Data Types:")
print(df.dtypes)

print("Churn Count:")
print(df["Churn"].value_counts())
print("\nChurn Percentage:")
print(df["Churn"].value_counts(normalize=True)*100)

provider_churn=df[df["Churn"]=="Yes"].groupby("TelecomProvider").size()

print("Provider-wise Churn:")
print(provider_churn)
print(type(df))

plan_churn=df[df["Churn"]=="Yes"].groupby("PlanType").size()

print("Plan-wise Churn:")
print(plan_churn)
print(type(df))

city_churn=df[df["Churn"]=="Yes"].groupby("City").size().sort_values(ascending=False)

print("City-wise Churn:")
print(city_churn)
print(type(df))

gender_churn=df[df["Churn"]=="Yes"].groupby("Gender").size()

print("Gender-wise Churn:")
print(gender_churn)
print(type(df))

tenure_churn=df[df["Churn"]=="Yes"].copy()
tenure_churn["TenureGroup"]=pd.cut(tenure_churn["TenureMonths"],bins=[0,12,24,36,float("inf")],
labels=["0-12 Months","13-24 Months","25-36 Months","Above 36 Months"])

print("Tenure-wise Churn:")
print(tenure_churn["TenureGroup"].value_counts().sort_index())

payment_churn=df[df["Churn"]=="Yes"].groupby("PaymentMethod").size()

print("Payment Method-wise Churn:")
print(payment_churn)
print(type(df))


reason_churn=df[df["Churn"]=="Yes"].groupby("ChurnReason").size().sort_values(ascending=False)

print("Churn Reason Analysis:")
print(reason_churn)
print(type(df))



provider_summary=df.groupby("TelecomProvider").agg(Total_Customers=("CustomerID","count"),
Churned_Customers=("Churn",lambda x: (x=="Yes").sum()))

provider_summary["Churn_Rate"]=(provider_summary["Churned_Customers"]/
provider_summary["Total_Customers"]*100).round(2)
print("Provider-wise Churn Rate:")
print(provider_summary)

plt.figure(figsize=(8,5))

sns.barplot(
    x="TelecomProvider",
    y="Churned_Customers",
    data=provider_summary
)
plt.title("Provider-wise Customer Churn")
plt.xlabel("Telecom Provider")
plt.ylabel("Churned Customers")
plt.tight_layout()
plt.show()


plt.figure(figsize=(8,5))

sns.countplot(
    data=df[df["Churn"]=="Yes"],
    x="PlanType"
)
plt.title("Plan-wise Customer Churn")
plt.xlabel("Plan Type")
plt.ylabel("Churned Customers")
plt.tight_layout()
plt.show() 

plt.figure(figsize=(10,6))
sns.countplot(
    data=df[df["Churn"]=="Yes"],
    y="City",
    order=df[df["Churn"]=="Yes"]
    ["City"].value_counts().index
)
plt.title("City-wise Customer Churn")
plt.ylabel("City")
plt.xlabel("Churned Customers")
plt.tight_layout()
plt.show() 


plt.figure(figsize=(7,5))
sns.countplot(
    data=df[df["Churn"]=="Yes"],
    y="Gender"
)
plt.title("Gender-wise Customer Churn")
plt.xlabel("Gender")
plt.ylabel("Churned Customers")
plt.tight_layout()
plt.show() 


tenure_data=df[df["Churn"]=="Yes"].copy()
tenure_data["TenureGroup"]=pd.cut(
    tenure_data["TenureMonths"],
    bins=[0,12,24,36,float("inf")],
    labels=["0-12 Months","13-24 Months","25-36 Months","Above 36 Months"]
)
plt.figure(figsize=(9,5))

sns.countplot(
    data=tenure_data,
    x="TenureGroup"
 )
plt.title("Tenure-wise Customer Churn")
plt.xlabel("Tenure Group")
plt.ylabel("Churned Customers")
plt.tight_layout()
plt.show()

payment_churn=df[df["Churn"]=="Yes"].groupby("PaymentMethod").size()
plt.figure(figsize=(9,5))

plt.bar(payment_churn.index,payment_churn.values)

plt.title("Payment Method-wise Customer Churn")
plt.xlabel("Payment Method")
plt.ylabel("Churned Customers")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()


reason_churn=df[df["Churn"]=="Yes"].groupby("ChurnReason").size().sort_values(ascending=False)
plt.figure(figsize=(9,5))

plt.bar(reason_churn.index,reason_churn.values)

plt.title("Customer Churn Reasons")
plt.xlabel("Churn Reason")
plt.ylabel("Number of Customers")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()


print("\n FINAL BUSINESS INSIGHTS")
print("Total Customers:",len(df))

print("Total Churned Customers:",(df["Churn"]=="Yes").sum())

print("Overall Churn Rate:", round((df["Churn"]=="Yes").mean()*100,2),"%")

print("\nProvider with Highest Churn Count:")
print(provider_churn.idxmax())

print("\nPlan with Highest Churn Count:")
print(plan_churn.idxmax())

print("\nCity with Highest Churn Count:")
print(city_churn.idxmax())

print("\nGender with Highest Churn Count:")
print(gender_churn.idxmax())

print("\nPayment Method with Highest Churn Count:")
print(payment_churn.idxmax())

print("\n Top Churn Reason:")
print(reason_churn.idxmax())


