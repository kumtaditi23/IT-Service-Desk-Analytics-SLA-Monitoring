import pandas as pd
df = pd.read_csv(
    "Dataset/incident_event_log.csv",
    low_memory=False
)

print(df.shape)

print("\nColumns:")
print(df.columns)

df.info()

df = df.replace('?', pd.NA)

# df.isnull().sum()

print("\n===== MISSING VALUES =====")
print(df.isnull().sum().sort_values(ascending=False))

print("\n===== SLA DISTRIBUTION =====")

print(df['made_sla'].value_counts())

print("\n===== SLA PERCENTAGE =====")

print(
    round(
        df['made_sla'].value_counts(normalize=True) * 100,
        2
    )
)

print("\n===== TOP 10 ASSIGNMENT GROUPS =====")

print(
    df['assignment_group']
    .value_counts()
    .head(10)
)

print("\n===== TOP 10 CATEGORIES =====")

print(
    df['category']
    .value_counts()
    .head(10)
)

reopened = (df['reopen_count'] > 0).sum()

print("\nReopened Tickets:", reopened)

print(
    "Reopen Rate:",
    round((reopened/len(df))*100,2),
    "%"
)

priority_sla = pd.crosstab(
    df['priority'],
    df['made_sla'],
    margins=True
)

print(priority_sla)

priority_analysis = df.groupby('priority').agg(
    Total_Tickets=('number','count'),
    SLA_Breaches=('made_sla', lambda x: (~x).sum())
)

priority_analysis['SLA_Breach_%'] = round(
    priority_analysis['SLA_Breaches']
    / priority_analysis['Total_Tickets'] * 100,
    2
)

print(priority_analysis)

reassignment_analysis = df.groupby(
    'reassignment_count'
).agg(
    Total_Tickets=('number','count'),
    SLA_Breaches=('made_sla', lambda x: (~x).sum())
)

reassignment_analysis['SLA_Breach_%'] = round(
    reassignment_analysis['SLA_Breaches']
    / reassignment_analysis['Total_Tickets'] * 100,
    2
)

print(reassignment_analysis.head(15))

group_analysis = df.groupby(
    'assignment_group'
).agg(
    Total_Tickets=('number','count'),
    SLA_Breaches=('made_sla', lambda x: (~x).sum())
)

group_analysis['SLA_Breach_%'] = round(
    group_analysis['SLA_Breaches']
    / group_analysis['Total_Tickets'] * 100,
    2
)

print(
    group_analysis
    .sort_values(
        'SLA_Breach_%',
        ascending=False
    )
    .head(10)
)

category_analysis = df.groupby(
    'category'
).agg(
    Total_Tickets=('number','count'),
    SLA_Breaches=('made_sla', lambda x: (~x).sum())
)

category_analysis['SLA_Breach_%'] = round(
    category_analysis['SLA_Breaches']
    / category_analysis['Total_Tickets'] * 100,
    2
)

print(
    category_analysis
    .sort_values(
        'Total_Tickets',
        ascending=False
    )
    .head(10)
)