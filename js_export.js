// Fill in the blanks
const file = [
    { id: 1, name: "Alice", role: "Admin" },
    { id: 2, name: "Bob", role: "User" },
    { id: 3, name: "Charlie", role: "Guest" }
];

const headers = Object.keys(file[0]); //What is the type of file? 
const js_result = [
    headers.join(","), //Joins the string with a comma
    ...file.map(row => //... is an iterator
        headers.map(h => row[h]).join(",") //maps/loops into each item and then it identified the value of that column and joins it. 
    )
].join("\n");
console.log(js_result);
