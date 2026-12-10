import fs from "node:fs";
const file = "src/pages/ProjectPage.tsx";
let s = fs.readFileSync(file, "utf8");
const reps = [
  // STEPS labels
  ["              {step.label}\n", "              {t(step.label)}\n"],
  // header
  ["Auto · {engineLabel(autoEngine(project.language))}", '{t("Auto")} · {engineLabel(autoEngine(project.language))}'],
  ["{project.id} · updated {new Date(project.updated_at).toLocaleString()}", '{project.id} · {t("updated")} {new Date(project.updated_at).toLocaleString()}'],
  // CastPanel
  ["<p className=\"panel-sub\">{cast.length} characters detected</p>", '<p className="panel-sub">{t("{n} characters detected", { n: cast.length })}</p>'],
  ['''                    {character.count} line{character.count === 1 ? "" : "s"} ·{" "}\n                    {isSuno\n                      ? t("Suno voice")\n                      : isChatterbox || isCosyVoice\n                        ? `${engineLabel(engine)} clone`\n                        : `${engineLabel(engine)} reference`}''',
   '''                    {t("{n} lines", { n: character.count })} ·{" "}\n                    {isSuno\n                      ? t("Suno voice")\n                      : isChatterbox || isCosyVoice\n                        ? `${engineLabel(engine)} ${t("clone")}`\n                        : `${engineLabel(engine)} ${t("reference")}`}'''],
  ["<SpeakerHigh size={12} />\n                        Voices\n", '<SpeakerHigh size={12} />\n                        {t("Voices")}\n'],
  ["`Voice ${(character.references?.length ?? 0) + 1}`", 't("Voice {n}", { n: (character.references?.length ?? 0) + 1 })'],
  ["name: `Voice ${(character.references?.length ?? 0) + 1}`,", 'name: t("Voice {n}", { n: (character.references?.length ?? 0) + 1 }),'],
  // SunoPersonaPicker
  ["aria-label={`Suno voice for ${character.name}`}", 'aria-label={t("Suno voice for {name}", { name: character.name })}'],
  ['{persona.persona_model === "style_persona" ? "style" : "voice"}', '{persona.persona_model === "style_persona" ? t("style") : t("voice")}'],
  // SunoImportRow
  ["aria-label={`Import Suno file as take for ${stem.speaker}`}", 'aria-label={t("Import Suno file as take for {name}", { name: stem.speaker })}'],
  // SunoStemFields
  ["<span>persona for {character.name}</span>", '<span>{t("Persona for {name}", { name: character.name })}</span>'],
  ["placeholder={`dialogue ${stem.id}`}", 'placeholder={t("dialogue {id}", { id: stem.id })}'],
  // RenderBoard toolbar
  ['''            {ready}/{project.stems.length} stems ready ·{" "}\n            {engineLabel(defaultEngine)} default{" "}\n            {defaultEngine === "suno" ? t("via BetterSuno") : t("on GPU")} · Whisper on CPU''',
   '''            {ready}/{project.stems.length} {t("stems ready")} ·{" "}\n            {engineLabel(defaultEngine)} {t("default")}{" "}\n            {defaultEngine === "suno" ? t("via BetterSuno") : t("on GPU")} · Whisper on CPU'''],
  ["batch {Math.min(batch.done.length + 1, batch.total)}", '{t("batch")} {Math.min(batch.done.length + 1, batch.total)}'],
  ['/>{" "}\n              extract vocals after render\n', '/>{" "}\n              {t("extract vocals after render")}\n'],
  // scene headings (2 occurrences)
  ["{scene.heading || `Scene ${scene.id}`}", '{scene.heading || t("Scene {n}", { n: scene.id })}'],
  // badge status
  ['''                          {busy\n                            ? rendering\n                              ? job?.status\n                              : aligning\n                                ? t("aligning")\n                                : job?.status\n                            : take\n                              ? `${stem.takes.length} take${stem.takes.length === 1 ? "" : "s"}`\n                              : t("not rendered")}''',
   '''                          {busy\n                            ? rendering\n                              ? job?.status\n                                ? t(job.status)\n                                : job?.status\n                              : aligning\n                                ? t("aligning")\n                                : job?.status\n                                  ? t(job.status)\n                                  : job?.status\n                            : take\n                              ? t("{n} takes", { n: stem.takes.length })\n                              : t("not rendered")}'''],
  ["{job?.message ||\n                                (aligning ? t(\"Aligning…\") : job?.status)}", '{job?.message ||\n                                (aligning ? t("Aligning…") : job?.status ? t(job.status) : "")}'],
  // render meta
  ["aria-label={`Source text for ${stem.speaker}`}", 'aria-label={t("Source text for {name}", { name: stem.speaker })}'],
  ["<span>{stem.line_ids.length} lines</span>", '<span>{stem.line_ids.length} {t("lines")}</span>'],
  ["<span>scene {stem.scene}</span>", '<span>{t("scene")} {stem.scene}</span>'],
  ["{take ? <span>{formatDuration(take.duration_s)} audio</span> : null}", '{take ? <span>{formatDuration(take.duration_s)} {t("audio")}</span> : null}'],
  ["<option value=\"\">{`${defaultLabel} (default)`}</option>", '<option value="">{`${defaultLabel} ${t("(default)")}`}</option>'],
  // align row
  ['''                          <span>\n                            align {alignment.lines.length}/{stem.line_ids.length} lines\n                          </span>''',
   '''                          <span>\n                            {t("align")} {alignment.lines.length}/{stem.line_ids.length} {t("lines")}\n                          </span>'''],
  ['<span>\n                            conf{" "}\n', '<span>\n                            {t("conf")}{" "}\n'],
  ['<span className="render-warn">{lowConfidence} low</span>', '<span className="render-warn">{lowConfidence} {t("low")}</span>'],
  // SoundBoard
  ['<p className="panel-sub">\n              {items.length} results · local folders, no upload needed\n            </p>', '<p className="panel-sub">\n              {items.length} {t("results")} · {t("local folders, no upload needed")}\n            </p>'],
  ['<p className="panel-sub">{project.cues.length} cues · music sits on the timeline, effects on their lines</p>', '<p className="panel-sub">{project.cues.length} {t("cues")} · {t("music sits on the timeline, effects on their lines")}</p>'],
  ['<option value="one_shot">one-shot</option>', '<option value="one_shot">{t("one-shot")}</option>'],
  ['<option value="bed">bed</option>', '<option value="bed">{t("bed")}</option>'],
  ['<option value="music">music</option>', '<option value="music">{t("music")}</option>'],
  ['<option value="instrumental">instrumental</option>', '<option value="instrumental">{t("instrumental")}</option>'],
  ['<option value="song">song</option>', '<option value="song">{t("song")}</option>'],
  ['''                  {cue.kind === "bed" ? "badge-violet" : "badge-accent"}\n                `}\n              >\n                {cue.kind}''',
   '''                  {cue.kind === "bed" ? "badge-violet" : "badge-accent"}\n                `}\n              >\n                {t(cue.kind)}'''],
  ['''                      ? `timeline · ${cue.position_s.toFixed(1)}s${cue.end_s != null ? `–${cue.end_s.toFixed(1)}s` : t(" → end")}`''',
   '''                      ? `${t("timeline")} · ${cue.position_s.toFixed(1)}s${cue.end_s != null ? `–${cue.end_s.toFixed(1)}s` : t(" → end")}`'''],
  // MixBoard
  ['onError(`Could not upload the impulse response: ${detail}`);', 'onError(t("Could not upload the impulse response: {d}", { d: detail }));'],
  ['/>{" "}\n            enable\n', '/>{" "}\n            {t("enable")}\n'],
  ['<label className="panel-sub">\n            wet{" "}\n', '<label className="panel-sub">\n            {t("wet")}{" "}\n'],
  // ProjectPage main
  ['setErrorDialog({ title: `Verification needed · ${stem.speaker}`, body: message });', 'setErrorDialog({ title: t("Verification needed · {name}", { name: stem.speaker }), body: message });'],
  ['window.confirm(`Delete “${project.title}”? This removes its project folder.`)', 'window.confirm(t("Delete “{title}”? This removes its project folder.", { title: project.title }))'],
  // CoveragePanel
  ["<span>{report?.unknown_lines ?? 0} unparsed</span>", '<span>{report?.unknown_lines ?? 0} {t("unparsed")}</span>'],
  ['<span>\n                  line {warning.source_line}: {warning.message}\n                </span>', '<span>\n                  {t("line")} {warning.source_line}: {warning.message}\n                </span>'],
  ["<span>+ {report.warnings.length - 4} more warnings</span>", '<span>{t("+ {n} more warnings", { n: report.warnings.length - 4 })}</span>'],
  // Parsed script header
  ['<p className="panel-sub">\n                {lineCount} lines · {report?.unknown_lines ?? 0} unparsed\n              </p>', '<p className="panel-sub">\n                {lineCount} {t("lines")} · {report?.unknown_lines ?? 0} {t("unparsed")}\n              </p>'],
];
for (const [a, b] of reps) {
  if (!s.includes(a)) console.log("MISS:", JSON.stringify(a.slice(0, 70)));
  s = s.split(a).join(b);
}
fs.writeFileSync(file, s);
console.log("done");
