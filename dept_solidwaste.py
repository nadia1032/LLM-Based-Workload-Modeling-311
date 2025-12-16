import ollama
import pandas as pd
import re

# Load the dataset
data = pd.read_csv("311_S.csv", low_memory=False, parse_dates=['Created Date', 'Completed At', 'Due At'])

df_solidwaste = data[(data['Department']=='PW - Waste')|(data['Department']=='CWS')|(data['Department']=='311')]

df_solidwaste['Description'] = df_solidwaste['Description'].fillna("").str.lower()

df_n = df_solidwaste
print("len of dept_solidwaste is: ",len(df_n))

# Function to generate workload and reasoning using Llama
def get_workload_and_reasoning(description):
    if not description:  # Skip empty descriptions
        return 0, "No description provided."
    
    # Define the prompt
    prompt = f"""
    Description: {description}
    Analyze the description and determine [generate a uniform output and dont write anything else]:
    - Workload (scale of 1 to 10).
    - Reasoning for the assigned workload.
    Output format:
    Workload: [workload]
    Reasoning: [reasoning]
    """
    
    try:
        # Call the Llama model
        response = ollama.chat(model='llama3:8b', messages=[{'role': 'user', 'content': prompt}])
        response_text = response['message']['content'].strip()
        
        # Parse the response
        lines = response_text.split("\n")
        workload = 0
        reasoning = ""
        
        if len(lines) >= 2 and ":" in lines[0] and ":" in lines[1]:
            workload_line = lines[0].split(":")
            reasoning_line = lines[1].split(":")
            
            if len(workload_line) > 1:
                workload = int(workload_line[1].strip())  # Extract workload
            if len(reasoning_line) > 1:
                reasoning = reasoning_line[1].strip()  # Extract reasoning
        
        return workload, reasoning
    except Exception as e:
        print(f"Error processing description: {description}\nError: {e}")
        return 0, "Error processing description."

# Process each description using a for loop
for index, row in df_n.iterrows():
    description = row['Description']
    workload, reasoning = get_workload_and_reasoning(description)
    
    # Update the DataFrame
    df_n.at[index, 'Workload'] = workload
    df_n.at[index, 'Reasoning'] = reasoning
    
    # Save the updated DataFrame to a new CSV file immediately
    df_n.loc[[index]].to_csv("Dept_solidwaste.csv", mode='a', index=False, header=not pd.io.common.file_exists("Dept_solidwaste.csv"))

