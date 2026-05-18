scores = [85, 87, 90, 94, 88] # read from UpworkGTNP.tasky_quality.scores
# Calculate average
avg = sum(scores) / len(scores)
# Conditional Logic
if avg > 95: 
    result = "Meeting Expecations"
else: 
    result = "Needs Improvement"
print(f"Average: {avg} - {result}")
