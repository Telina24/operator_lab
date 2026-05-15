import pandas as pd 
sample_dict = [
    {"id": 1, "name": "Alice", "role": "Admin"},
    {"id": 2, "name": "Bob", "role": "User"},
    {"id": 3, "name": "Charlie", "role": "Guest"}
]
py_result = pd.DataFrame(sample_dict).to_csv(index=False) 
print(py_result)
df = pd.read_csv("python_output.csv")
print(df)