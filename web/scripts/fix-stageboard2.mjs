import fs from "node:fs";
const file = "src/components/StageBoard.tsx";
let s = fs.readFileSync(file, "utf8");

// 1. spatial renderer warning tail
s = s.replace(
  /(<strong>\{t\("Spatial renderer not installed\."\)\}<\/strong>) Build it with\{" "\}\n(\s*)(<code>python scripts\/build_spatial\.py<\/code>); until then the mix stays dry\./,
  '$1 {t("Build it with")}{" "}\n$2$3{t("; until then the mix stays dry.")}',
);

// 2. order {order}
s = s.replace(
  /^(\s*)order \{order\}$/m,
  '$1{t("order")} {order}',
);

// 3. actor aria-label templates
s = s.replace(
  /`\$\{actor\.speaker\}, \$\{distance\.toFixed\(1\)\} metres` \+\n(\s*)\(motion \? `, walks \$\{pathLength\(motion\)\} m` : ""\)/,
  't("{name}, {d} metres", { name: actor.speaker, d: distance.toFixed(1) }) +\n$1(motion ? t(", walks {d} m", { d: pathLength(motion) }) : "")',
);

// 4. walk hint paragraph
s = s.replace(
  />A walk is two keyframes on the scene clock; drag the handles on the board\s*\n\s*or edit the numbers\.</,
  '>{t(\n                  "A walk is two keyframes on the scene clock; drag the handles on the board or edit the numbers.",\n                )}<',
);

fs.writeFileSync(file, s);
console.log("done");
