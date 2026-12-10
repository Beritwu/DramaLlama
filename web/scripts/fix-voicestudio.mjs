import fs from "node:fs";
const file = "src/components/VoiceStudio.tsx";
let s = fs.readFileSync(file, "utf8");
const reps = [
  ["{SOURCE_LABELS[source]}", "{t(SOURCE_LABELS[source])}"],
  ['<span className="badge">Legacy</span>', '<span className="badge">{t("Legacy")}</span>'],
  ["aria-label={`Preview ${entry.name}`}", 'aria-label={t("Preview {name}", { name: entry.name })}'],
  ["aria-label={`Preview ${name || result.reference.name}`}", 'aria-label={t("Preview {name}", { name: name || result.reference.name })}'],
  ["Use as this character&apos;s default voice", '{t("Use as this character\'s default voice")}'],
  ["<SpeakerHigh size={16} weight=\"fill\" /> Voices for {character.name}", '<SpeakerHigh size={16} weight="fill" /> {t("Voices for {name}", { name: character.name })}'],
  ['? `${isCosyVoice ? "CosyVoice" : "Breeze"} clones from a 6–11 s clip plus its exact transcript.`', '? t("{engine} clones from a 6–11 s clip plus its exact transcript.", { engine: isCosyVoice ? "CosyVoice" : "Breeze" })'],
  ['? "Chatterbox clones directly from an uploaded sample; no transcript is needed."', '? t("Chatterbox clones directly from an uploaded sample; no transcript is needed.")'],
  [': "Manage this character\'s reference voices."}', ': t("Manage this character\'s reference voices.")}'],
  ["? `Elapsed ${formatDuration(designElapsed)} · `", '? t("Elapsed {d} · ", { d: formatDuration(designElapsed) })'],
  ["Stored before voice metadata existed.\n                          {character.ref_text\n                            ? \" The transcript is available.\"\n                            : \" No transcript is stored yet.\"}", '{t("Stored before voice metadata existed.")}\n                          {character.ref_text\n                            ? t(" The transcript is available.")\n                            : t(" No transcript is stored yet.")}'],
  ["placeholder={`Sample ${references.length + 1}`}", 'placeholder={t("Sample {n}", { n: references.length + 1 })}'],
  ["`Sample ${(character.references?.length ?? 0) + 1}`", 't("Sample {n}", { n: (character.references?.length ?? 0) + 1 })'],
  ["parts.push(`${Math.round(entry.transcript_confidence * 100)}% confidence`);", 'parts.push(t("{p}% confidence", { p: Math.round(entry.transcript_confidence * 100) }));'],
  ["aria-label={`Voice direction for ${character?.name ?? speaker}`}", 'aria-label={t("Voice direction for {name}", { name: character?.name ?? speaker })}'],
  // trailing text after the Elapsed ternary inside the same <p>
  ['? t("Elapsed {d} · ", { d: formatDuration(designElapsed) })\n                  : ""}\n                Breeze loads the model and generates a 6–11 s reference. This can\n                take a minute or two.',
   '? t("Elapsed {d} · ", { d: formatDuration(designElapsed) })\n                  : ""}\n                {t(\n                  \"Breeze loads the model and generates a 6–11 s reference. This can take a minute or two.\",\n                )}'],
];
for (const [a, b] of reps) {
  if (!s.includes(a)) console.log("MISS:", JSON.stringify(a.slice(0, 60)));
  s = s.split(a).join(b);
}
fs.writeFileSync(file, s);
console.log("done");
