const scores = [85, 87, 90, 94, 88]; // read from UpworkGTNP.tasky_quality.scores
// Calculate average
// .reduce() adds each number (b) to the total (a)
const avg = scores.reduce((a, b) => a + b, 0) / scores.length;
// Conditional Logic (Ternary Operator)
const result = (avg > 95) ? "Meeting Expectations" : "Needs Improvement";
console.log(`Average: ${avg} - ${result}`);