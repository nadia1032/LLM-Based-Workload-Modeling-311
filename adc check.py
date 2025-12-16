import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("Dept_solidwaste3.csv", parse_dates=['Created Date','Completed At'])

# df['Created Date'] = pd.to_datetime(df['Created Date'], format='mixed')
# df['Completed At'] = pd.to_datetime(df['Completed At'], format='mixed')

# df['ADC'] = df['Completed At'] - df['Created Date']

df_n = df

# df_n = df_n[df_n['ADC'] > pd.Timedelta(0)]
# df_n = df_n[df_n['ADC'] < '80 days 00:00:00']
# df_n['ADC'] = df_n['ADC'].dt.days

df_new = df_n[["Department", "Request Type", "Created Date", "Completed At", "Description", "ADC" ,"Workload", "Reasoning"]]



# df_new = df_new[(df_new['Request Type']=="Brush Collection") |
#                 (df_new['Request Type']=="TrashFlash/Bulk Item")|
#                 (df_new['Request Type']=="Illegal Dumping")|
#                 (df_new['Request Type']=="Garbage Cont RPR/RPL")|
#                 (df_new['Request Type']=="Garbage Missed") |
#                 (df_new['Request Type']=="Bagged Yard Waste")|
#                 (df_new['Request Type']=="Sway Car Request")|
#                 (df_new['Request Type']=="New Garbage Containr")|
#                 (df_new['Request Type']=="Pothole")|
#                 (df_new['Request Type']=="Recycle Missed") ]

plt.barh(df_new['Request Type'], df_new['ADC'], color = "orange")
plt.show()

plt.barh(df_new['Request Type'], df_new['Workload'], color = "orange")
plt.show()


df_new.plot(x="Workload", y ="ADC" , kind="scatter", figsize=(10,10))
plt.show()

correlation_results = []

for req_type in df_new["Request Type"].unique():
    req_df = df_new[df_new["Request Type"] == req_type]
    
    if len(req_df) > 1:  # Ensuring there are at least 2 data points to compute pearson correlation
        corr_value = req_df["ADC"].corr(req_df["Workload"])
    else:
        corr_value = None

    # Appending results as a dictionary
    correlation_results.append({"Request Type": req_type, "Correlation": corr_value})


# Convert results into a DataFrame
correlation_df = pd.DataFrame(correlation_results)

# Save to CSV if needed
correlation_df.to_csv("correlation_results.csv", index=False)

# Display results
print(correlation_df)

correlation_df = correlation_df.dropna()

# Sort values for better readability
correlation_df = correlation_df.sort_values(by="Correlation")

# Plot bar chart
plt.figure(figsize=(12, 6))
plt.barh(correlation_df["Request Type"], correlation_df["Correlation"], color="skyblue")
plt.xlabel("Pearson Correlation")
plt.ylabel("Request Type")
plt.title("Correlation between ADC and Workload for Each Request Type")
plt.axvline(x=0, color="gray", linestyle="--")  # Add a vertical line at 0 for reference
plt.show()


