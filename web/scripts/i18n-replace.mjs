// Mechanical i18n replacement: wraps listed English strings in t("...").
// Usage: node scripts/i18n-replace.mjs <file.tsx> <strings.json>
// strings.json: ["Exact English string", ...]
// Handles: JSX text nodes (>Text<), double/single-quoted literals.
// Template literals with ${} are left for manual edits.
import fs from "node:fs";
import path from "node:path";

const [file, listFile] = process.argv.slice(2);
const strings = JSON.parse(fs.readFileSync(listFile, "utf8"));
let src = fs.readFileSync(file, "utf8");
const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
const report = [];

for (const s of [...strings].sort((a, b) => b.length - a.length)) {
  let count = 0;
  // JSX text nodes: >\s*STR\s*<  ->  >{t("STR")}<
  const jsxRe = new RegExp(`>([ \\t\\r\\n]*)${esc(s)}([ \\t\\r\\n]*)<`, "g");
  src = src.replace(jsxRe, (_, a, b) => `>${a}{t(${JSON.stringify(s)})}${b}<`);
  // Quoted literals (whole literal only).
  for (const q of ['"', "'"]) {
    const lit = `${q}${s}${q}`;
    let idx = src.indexOf(lit);
    while (idx !== -1) {
      // skip if already inside a t(...) call
      const before = src.slice(Math.max(0, idx - 4), idx);
      if (!/t\($/.test(before) && !before.endsWith("t(")) {
        // JSX attribute (no space before =): the = stays, add braces around t(...)
        const wrapped = before.endsWith("=") ? `{t(${lit})}` : `t(${lit})`;
        src = src.slice(0, idx) + wrapped + src.slice(idx + lit.length);
        count += 1;
      }
      idx = src.indexOf(lit, idx + lit.length + 8);
    }
  }
  report.push([s, count]);
}

if (src !== fs.readFileSync(file, "utf8")) {
  const spec = fs.existsSync(path.join(path.dirname(file), "i18n.ts"))
    ? "./i18n"
    : "../i18n";
  if (!src.includes('from "./i18n"') && !src.includes('from "../i18n"')) {
    const importLine = `import { t } from "${spec.replace(/\\/g, "/")}";`;
    // insert after last top-of-file import
    const lines = src.split("\n");
    let last = -1;
    for (let i = 0; i < Math.min(lines.length, 60); i += 1) {
      if (/^import .*;\r?$|^} from ".*";\r?$/.test(lines[i])) last = i;
    }
    lines.splice(last + 1, 0, importLine);
    src = lines.join("\n");
  }
  fs.writeFileSync(file, src);
}
for (const [s, c] of report) console.log(String(c).padStart(3), s);

// Fix pass: JSX attributes written as attr=t("...") need braces.
src = src.replace(/=t\(("(?:[^"']*)")\)/g, "={t($1)}").replace(/=t\(('(?:[^']*)')\)/g, "={t($1)}");
if (src !== fs.readFileSync(file, "utf8")) fs.writeFileSync(file, src);
