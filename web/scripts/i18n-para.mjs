import fs from "node:fs";
const file = process.argv[2];
let s = fs.readFileSync(file, "utf8");

// [englishSource, normalizedPattern, indent] — multi-line JSX text -> t()
const paras = JSON.parse(fs.readFileSync(process.argv[3], "utf8"));
const reEsc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");

for (const p of paras) {
  const pat = reEsc(p.en).replace(/ /g, "\\s*");
  const re = new RegExp(`>([ \\t\\r\\n]*)${pat}([ \\t\\r\\n]*)<`);
  const m = s.match(re);
  if (!m) {
    console.log("MISS:", p.en.slice(0, 60));
    continue;
  }
  s = s.replace(re, `>${m[1]}{t(${JSON.stringify(p.en)})}${m[2]}<`);
  console.log("OK:", p.en.slice(0, 60));
}
fs.writeFileSync(file, s);
