import fs from "node:fs";
const file = "src/pages/SettingsPage.tsx";
let s = fs.readFileSync(file, "utf8");
const re =
  /\{models\.length\} usable model\{models\.length === 1 \? "" : "s"\}\s*\{excludedCount > 0\s*\? ` · \$\{excludedCount\} hidden \(embeddings\)`\s*: ""\}/;
const m = s.match(re);
if (!m) {
  console.log("MISS");
} else {
  s = s.replace(
    re,
    `{t("{n} usable models", { n: models.length })}\n                  {excludedCount > 0\n                    ? t(" · {n} hidden (embeddings)", { n: excludedCount })\n                    : ""}`,
  );
  console.log("OK");
}
fs.writeFileSync(file, s);
