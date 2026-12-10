import fs from "node:fs";
import path from "node:path";

// 1. collect all t("...") keys from src
const keys = new Set();
function walk(d) {
  for (const e of fs.readdirSync(d, { withFileTypes: true })) {
    const p = path.join(d, e.name);
    if (e.isDirectory()) walk(p);
    else if (/\.tsx?$/.test(e.name)) {
      const s = fs.readFileSync(p, "utf8");
      for (const m of s.matchAll(/\bt\(\s*"((?:[^"\\]|\\.)*)"/g)) {
        keys.add(JSON.parse(`"${m[1]}"`));
      }
    }
  }
}
walk("src");

// 2. dictionary keys from i18n.ts (quoted + bare identifier keys)
const i18n = fs.readFileSync("src/i18n.ts", "utf8");
const dictBlock = i18n.slice(i18n.indexOf("const zh"), i18n.indexOf("function loadLang"));
const dictKeys = new Set();
for (const m of dictBlock.matchAll(/"((?:[^"\\]|\\.)*)"\s*:/g)) dictKeys.add(JSON.parse(`"${m[1]}"`));
for (const m of dictBlock.matchAll(/^\s{2}([A-Za-z_$][\w$]*|true|false|null)\s*:/gm)) dictKeys.add(m[1]);

// 3. dynamic t() calls
const dynamic = [];
for (const [, code] of [["t(step.label)"], ["t(job.status)"], ["t(cue.kind)"], ["t(SOURCE_LABELS[source])"]]) {
  dynamic.push(code);
}
console.log("static keys:", keys.size, "| dict keys:", dictKeys.size);
const missing = [...keys].filter((k) => !dictKeys.has(k));
console.log("MISSING (" + missing.length + "):");
for (const k of missing.sort()) console.log("  " + JSON.stringify(k));
console.log("dynamic:", dynamic.join(", "));
