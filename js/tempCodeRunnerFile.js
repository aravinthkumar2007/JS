outerLoop:
for (let m = 0; m < 3; m++) {
    for (let n = 0; n < 3; n++) {
        if (n === 1) break outerLoop; // Exits both loops
        console.log("labeled statement:", `m=${m}, n=${n}`);
    }
}