import fs from "node:fs";
const file = "src/components/StageBoard.tsx";
let s = fs.readFileSync(file, "utf8");
const reps = [
  // spatial renderer warning: "Build it with <code>…</code>; until then…"
  [
    '<strong>{t("Spatial renderer not installed.")}</strong> Build it with{" "}\n            <code>python scripts/build_spatial.py</code>; until then the mix stays dry.',
    '<strong>{t("Spatial renderer not installed.")}</strong> {t("Build it with")}{" "}\n            <code>python scripts/build_spatial.py</code>{t("; until then the mix stays dry.")}',
  ],
  [
    "title={`${(order + 1) * (order + 1)} Ambisonic channels`}",
    'title={t("{n} Ambisonic channels", { n: (order + 1) * (order + 1) })}',
  ],
  ["              order {order}\n", "              {t(\"order\")} {order}\n"],
  ["{item.heading || `Scene ${item.id}`}", '{item.heading || t("Scene {n}", { n: item.id })}'],
  [
    "? `rendering preview… ${Math.round((previewJob?.progress ?? 0) * 100)}%`",
    '? t("rendering preview… {p}%", { p: Math.round((previewJob?.progress ?? 0) * 100) })',
  ],
  [
    "`${actor.speaker}, ${distance.toFixed(1)} metres` +\n                      (motion ? `, walks ${pathLength(motion)} m` : \"\")",
    't("{name}, {d} metres", { name: actor.speaker, d: distance.toFixed(1) }) +\n                      (motion ? t(", walks {d} m", { d: pathLength(motion) }) : "")',
  ],
  [
    "aria-label={`waypoint ${index + 1} at ${key[0].toFixed(1)} seconds`}",
    'aria-label={t("waypoint {n} at {t} seconds", { n: index + 1, t: key[0].toFixed(1) })}',
  ],
  [
    "aria-label={`remove waypoint ${index + 1}`}",
    'aria-label={t("remove waypoint {n}", { n: index + 1 })}',
  ],
  [
    "Rendering the scene preview… {Math.round((previewJob?.progress ?? 0) * 100)}%",
    '{t("Rendering the scene preview…")} {Math.round((previewJob?.progress ?? 0) * 100)}%',
  ],
  [
    "`a preview for scene ${jobScene} is still rendering — try again when it finishes`",
    't("a preview for scene {n} is still rendering — try again when it finishes", { n: jobScene })',
  ],
  [
    '{room.reflections === 0 ? t("off") : `order ${room.reflections}`}',
    '{room.reflections === 0 ? t("off") : t("order {n}", { n: room.reflections })}',
  ],
  [
    "{distance.toFixed(2)} m away, {bearing}°",
    '{distance.toFixed(2)} {t("m away")}, {bearing}°',
  ],
  [
    "walks {pathLength(path)} m, {path.keys[0][0].toFixed(1)} s →{\" \"}",
    '{t("walks")} {pathLength(path)} m, {path.keys[0][0].toFixed(1)} s →{\" \"}',
  ],
  [
    "drag to move · arrow keys nudge 25 cm (Shift: 1 m)",
    '{t("drag to move · arrow keys nudge 25 cm (Shift: 1 m)")}',
  ],
];
for (const [a, b] of reps) {
  if (!s.includes(a)) console.log("MISS:", JSON.stringify(a.slice(0, 70)));
  s = s.split(a).join(b);
}
fs.writeFileSync(file, s);
console.log("done");
