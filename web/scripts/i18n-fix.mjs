import fs from "node:fs";
const [file, repsFile] = process.argv.slice(2);
let s = fs.readFileSync(file, "utf8");
const reps = JSON.parse(fs.readFileSync(repsFile, "utf8"));
for (const [a, b] of reps) {
  if (!s.includes(a)) console.log("MISS:", JSON.stringify(a.slice(0, 70)));
  s = s.split(a).join(b);
}
fs.writeFileSync(file, s);
console.log("done");
