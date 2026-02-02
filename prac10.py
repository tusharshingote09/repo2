import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


data = pd.read_csv("D:\\Essential\\prac10\\loan.csv")


print(data.info())

sns.countplot(data=data, x="Gender")
plt.title("Gender Count")
plt.ylabel("Count")
plt.show()


gender_counts = data['Gender'].value_counts()

plt.bar(gender_counts.index, gender_counts.values)
plt.title("Gender Distribution")
plt.xlabel("Gender")
plt.ylabel("Count")
plt.show()


sns.barplot(x=gender_counts.index, y=gender_counts.values)
plt.title("Gender Distribution (Seaborn)")
plt.show()


dependents = data['Dependents'].value_counts()

plt.figure(figsize=(6,6))
plt.pie(dependents.values, labels=dependents.index, autopct='%1.1f%%')
plt.title("Dependents Distribution")
plt.show()


plt.scatter(data["ApplicantIncome"], data["LoanAmount"])
plt.title("Applicant Income vs Loan Amount")
plt.xlabel("ApplicantIncome")
plt.ylabel("LoanAmount")
plt.show()


sns.scatterplot(data=data, x="ApplicantIncome", y="LoanAmount")
plt.title("Applicant Income vs Loan Amount (Seaborn)")
plt.show()


sns.jointplot(data=data, x="LoanAmount", y="ApplicantIncome", kind="scatter")
plt.suptitle("Joint Plot of Loan Amount & Applicant Income")
plt.show()


sns.countplot(data=data, x="Education", hue="Loan_Status")
plt.title("Education vs Loan Status")
plt.show()


sns.barplot(data=data, x="Gender", y="ApplicantIncome")
plt.title("Average Applicant Income by Gender")
plt.show()


sns.boxplot(data=data, x="Self_Employed", y="ApplicantIncome")
plt.title("Self Employed vs Applicant Income")
plt.show()


sns.violinplot(data=data, x="Property_Area", y="LoanAmount")
plt.title("Property Area vs Loan Amount")
plt.show()


sns.displot(data=data, x="ApplicantIncome", hue="Married", kind="kde")
plt.show()


sns.barplot(data=data, x="Gender", y="ApplicantIncome", hue="Loan_Status")
plt.title("Income by Gender & Loan Status")
plt.show()


sns.pairplot(data.select_dtypes(include=['number']))
plt.show()


numeric_data = data.select_dtypes(include=['number'])
corr_matrix = numeric_data.corr()

plt.figure(figsize=(10,8), dpi=70)
sns.heatmap(corr_matrix, annot=True, fmt=".2f", linewidths=.5)
plt.title("Correlation Heatmap")
plt.show()
