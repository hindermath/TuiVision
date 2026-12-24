// DE: Nur die Projektregeln ergänzen das portable Preset-Schema 2.0.
// EN: Project rules extend the portable 2.0 schema without modifying the presets.
import fs from "node:fs";
import path from "node:path";
import {createHash} from "node:crypto";
import {isDeepStrictEqual as same} from "node:util";

export const history = "requirements/intakes/series/tui-vision-delivery/manifest.json";
export const series = "requirements/intakes/series/tvision-realignment";
export const followUp = "requirements/intakes/active/Lastenheft_25_Feature046-Evidence-Provenance-Closure.md";
const active = "requirements/intakes/active/";
const archive = "requirements/intakes/archive/";
const names = ["Konformitaetsprofil", "Host-Terminalbetrieb", "Tvdemo-Kern",
  "Views-Desktop-Darstellung", "Dialoge-Controls", "Editor-Dateien", "Ressourcen-Hilfe", "Gesamtabnahme"];
const hard = [[1,2], [2,3], [3,4], [4,5], [5,6], [5,7], [6,8], [7,8]];
const hash = text => createHash("sha256").update(text.replace(/^\uFEFF/, "").replace(/\r\n?/g, "\n")).digest("hex");
function requireThat(ok, reason) {
  if (!ok) throw new Error(`Intake governance: ${reason}`);
}

// DE: Vor dem Lesen jeden Pfadteil prüfen. Keine Umleitung über symbolische Links.
// EN: Validate every component before reading. Never follow symbolic links.
function read(root, file, optional = false) {
  let current = root;
  for (const part of file.split("/")) {
    requireThat(/^[a-zA-Z0-9._-]+$/.test(part) && ![".", ".."].includes(part), "invalid path");
    current = path.join(current, part);
    const stat = fs.lstatSync(current, {throwIfNoEntry:false});
    if (optional && !stat) return null;
    requireThat(stat && !stat.isSymbolicLink(), `missing or linked path ${file}`);
  }
  const stat = fs.statSync(current);
  requireThat(stat.isFile() && stat.size <= 2_000_000, `invalid file ${file}`);
  return fs.readFileSync(current, "utf8");
}

function checkReview(root, manifest) {
  const raw = read(root, `${series}/intake-review-result.json`, true);
  if (raw === null) return false;
  const review = JSON.parse(raw);
  const requestPath = `${series}/intake-review-request.json`;
  const requestText = read(root, requestPath);
  const request = JSON.parse(requestText);
  const targets = manifest.orderedTargets.map(({path, role}) => ({path, role}));
  const pairs = entries => entries.map(({path, role}) => ({path, role}));
  requireThat(review.schemaVersion === "1.1" && request.schemaVersion === "1.1" &&
    review.mode === "Series" && review.policy && request.policy === review.policy &&
    ["Ready","ReadyWithAcceptedRisks","NeedsClarification","NeedsRemediation","Rejected"].includes(review.status) &&
    request.mode === "Series" && review.reviewId && request.reviewId === review.reviewId &&
    review.requestEvidence?.path === requestPath && review.requestEvidence.normalizedSha256 === hash(requestText) &&
    same(pairs(request.targets), targets) && same(pairs(review.targets), targets) &&
    same(request.series?.orderedTargetPaths, targets.map(t => t.path)) &&
    same(request.series?.roots, manifest.roots) &&
    same(request.series?.dependencies, manifest.dependencies.map(({from,to,kind}) => ({from,to,kind}))) &&
    review.targets.every((t,i) => t.normalizedSha256 === manifest.orderedTargets[i].normalizedSha256),
    "series review or request drift");
  if (review.status === "ReadyWithAcceptedRisks") {
    requireThat(review.acceptedRisks?.length > 0 && review.acceptedRisks.every(r =>
      r.acceptedByType === "Human" && r.evidence && r.owner && r.acceptedAt), "human risk acceptance missing");
    return true;
  }
  return review.status === "Ready";
}

// DE: Eine vorgeschlagene Serie besitzt weder ein aktives Manifest noch Startrechte.
// EN: A proposal has no live manifest and cannot authorize a feature run.
export const draftRoot = "specs/intake-authoring-operations/97fbf552-1986-4ca0-a8e0-b2a4ac19c539";
function pendingSeries(root, pending) {
  const file = `${draftRoot}/series-proposal.json`;
  requireThat(pending?.status === "Proposed" && pending.publicationApproved === false &&
    pending.proposal === file && pending.intendedManifest === `${series}/manifest.json` &&
    read(root,pending.intendedManifest,true) === null && read(root,`${series}/receipt.json`,true) === null,
    "pending series must stay unpublished");
  const raw = read(root,file);
  const proposal = JSON.parse(raw);
  const operation = JSON.parse(read(root,`${draftRoot}/operation.json`));
  const body = read(root,`${draftRoot}/proposal.json`);
  const plan = JSON.parse(body);
  requireThat(hash(raw) === pending.normalizedSha256 && proposal.members.length === names.length &&
    proposal.seriesId === "0dc67322-b03f-406b-8234-200000000001" &&
    proposal.proposalNormalizedSha256 === hash(body) && operation.proposalNormalizedSha256 === hash(body) &&
    [proposal,operation,plan].every(x => x.status === "Proposed" && x.operationId === path.basename(draftRoot)) &&
    proposal.approval.approved === false && operation.approval.approved === false &&
    plan.implementationAuthorized === false && plan.publicationScope === "ReviewableDraftPackageOnly",
    "draft proposal or approval drift");

  // DE: Auch verlinkte Prüfregeln und die beiden ergänzten Pilotquellen binden.
  // EN: Bind the linked acceptance rules and the two extra pilot sources too.
  requireThat(plan.draftEdition === 3 && plan.remoteAuthorized === false &&
    plan.moduleSelection?.status === "Proposed" && plan.moduleSelection.approved === false &&
    plan.moduleSelection.submitForApproval === "TVR01" &&
    same(plan.moduleSelection.shell, {
      scope:"Agreed", stage:"TVR08", preferred:"pwsh",
      fallback:{NativeWindows:"powershell.exe", macOS:"bash", WSL2Ubuntu:"bash", Unix:"bash"}
    }) &&
    ["modules.md","common-contract.md","approved-decisions.md"].every(name => plan.supportingFiles?.[name]) &&
    hash(read(root,`${draftRoot}/conformance-inventory.json`)) === plan.sourceReview.inventorySha256 &&
    Object.entries(plan.supportingFiles).every(([relative, digest]) =>
      hash(read(root,`${draftRoot}/${relative}`)) === digest), "draft mismatch: supporting evidence");
  const drafts = proposal.members.map((member,i) => {
    const stem = `Tvision-${names[i]}`;
    const name = `Lastenheft_${stem}.md`;
    const staged = `${draftRoot}/staging/intakes/${name}`;
    const bindingFile = `${draftRoot}/staging/draft-bindings/${stem}.json`;
    const binding = JSON.parse(read(root,bindingFile));
    const text = read(root,staged);
    const english = text.match(/^## Requirements intake: (.+)$/m)?.[1];
    requireThat(member.path === staged && member.receiptPath === bindingFile && member.order === i+1 &&
      member.intendedTarget === active+name && read(root,active+name,true) === null &&
      binding.intakeId === member.intakeId && binding.stagedPath === staged &&
      binding.intendedTarget === member.intendedTarget && binding.documentType === "IntakeDraftBinding" &&
      binding.publicationApproved === false && binding.promptState === "Blocked" &&
      binding.normalizedSha256 === member.normalizedSha256 && member.normalizedSha256 === hash(text) &&
      text.includes("**Status:** DraftForApproval") && text.includes("**PromptState:** Blocked") &&
      text.split("BLOCKED - DO NOT RUN").length === 3 && english, `unpublished draft mismatch: ${name}`);
    return {path:staged, title:member.title, english};
  });
  return {pending:true, file, drafts, members:[]};
}

function draftOrder(model, historicalOrder) {
  const rows = model.drafts.map((m,i) => `| TVR0${i+1} | [${m.title}](${m.path}) / ${m.english} |`);
  return [
    "# Lastenheft-Abarbeitungsreihenfolge / Requirements processing order", "",
    "## Vorgeschlagene Reihenfolge / Proposed order", "",
    `[Serienvorschlag / Series proposal](${model.file}) · **Nicht aktiv / Inactive**`, "",
    "Alle acht Lastenhefte sind Entwürfe. Keines ist zur Ausführung freigegeben.",
    "All eight intakes are drafts. None is approved for execution.", "",
    "| Etappe / Stage | Entwurf / Draft |", "| --- | --- |", ...rows, "",
    `Der [Evidence-Folgeauftrag](${followUp}) bleibt offen und nachrangig.`,
    "The evidence follow-up remains open at lower priority.", "",
    "## Abgeschlossene historische Reihe / Completed historical series", "",
    historicalOrder.replace(/^# /,"### ")
  ].join("\n");
}


function checkInventory(root) {
  const inventoryText = read(root,"requirements/tvision-conformance-inventory.json");
  const inventory = JSON.parse(inventoryText);
  const profile = JSON.parse(read(root,"requirements/tvision-conformance-profile.json"));
  requireThat(profile.inventoryPath === "requirements/tvision-conformance-inventory.json" &&
    profile.inventorySha256 === createHash("sha256").update(inventoryText).digest("hex") &&
    inventory.families?.length === 16 &&
    inventory.families.every((f,i) => f.id === `F${String(i+1).padStart(2,"0")}` &&
      Number.isInteger(f.ownerStage) && f.ownerStage >= 1 && f.ownerStage <= 8), "family ownership or inventory drift");
}

export function projectSeries(root) {
  const config = JSON.parse(read(root, "requirements/intake-governance-config.json"));
  const file = config.collections?.seriesManifest;
  requireThat(config.schemaVersion === "2.0" && config.inventoryMode === "SeriesManifest", "unsupported portable schema");
  if (file === history && !Object.hasOwn(config,"projectSchemaVersion")) {
    requireThat(!["pendingSeries","historicalSeriesManifests","openFollowUpIntakes","priorityPolicy"].some(k => k in config),
      "missing project schema");
    return null;
  }
  const pending = Object.hasOwn(config,"pendingSeries");
  requireThat(config.projectSchemaVersion === "2.1" && file === (pending ? history : `${series}/manifest.json`) &&
    config.collections.active === active.slice(0,-1) && config.collections.archive === archive.slice(0,-1) &&
    same(config.historicalSeriesManifests,[history]) && same(config.openFollowUpIntakes,[followUp]) &&
    config.priorityPolicy === "NewSeriesBeforeOpenEvidenceFollowUp", "invalid series, history or follow-up");
  read(root, followUp);
  read(root, "Pflichtenheft.md");
  read(root, "Lastenheft_Abarbeitungsreihenfolge.md");
  const historical = JSON.parse(read(root, history));
  requireThat(historical.status === "Completed" && historical.orderedTargets.length === 10 &&
    historical.orderedTargets.every(t => t.status === "Completed" && t.path.startsWith(archive)),
    "historical series reopened");
  checkInventory(root);
  if (pending) return pendingSeries(root,config.pendingSeries);
  const source = read(root, file);
  const manifest = JSON.parse(source);
  const targets = manifest.orderedTargets;
  requireThat(manifest.schemaVersion === "1.0" && manifest.documentType === "IntakeSeriesManifest" &&
    manifest.seriesId === "0dc67322-b03f-406b-8234-200000000001" && targets?.length === 8,
    "unknown series or target count");
  const receipt = JSON.parse(read(root, `${series}/receipt.json`));
  requireThat(receipt.documentType === "IntakeSeriesReceipt" && receipt.status === "Ready" &&
    receipt.seriesId === manifest.seriesId && receipt.manifest?.path === file &&
    receipt.manifest.normalizedSha256 === hash(source), "manifest receipt drift");

  const members = targets.map((target, i) => {
    const stem = `Lastenheft_Tvision-${names[i]}`;
    const original = active + stem + ".md";
    const done = target.status === "Completed";
    const prefix = archive + stem;
    requireThat(done ? target.path.startsWith(prefix) && /^\.\d{3}-[a-z0-9-]+\.md$/.test(target.path.slice(prefix.length))
      : ["Eligible","Pending","Blocked","Active"].includes(target.status) && target.path === original,
      `unknown target path or lifecycle at TVR0${i+1}`);
    const id = `0dc67322-b03f-406b-8234-10000000000${i+1}`;
    const text = read(root, target.path);
    if (done) {
      // DE: Das Umbenennen allein darf kein Abschlussnachweis sein.
      // EN: Renaming a file alone cannot prove completion.
      const branch = target.path.slice(prefix.length+1,-3);
      const proof = JSON.parse(read(root, `specs/${branch}/autonomous-run-state.json`));
      requireThat(proof.branch === branch && proof.featurePath === `specs/${branch}` &&
        proof.status === "Completed" && proof.acceptedArtifacts?.some(a =>
          a.path === target.path && a.sha256 === target.normalizedSha256), "missing completion evidence");
    }
    requireThat(target.role === (i === 0 ? "Primary" : "OrderedMember") &&
      (target.intakeId === undefined || target.intakeId === id) &&
      text.includes(`**Intake-ID:** ${id}`) && text.includes("**Status:** ReadyForReview") &&
      !text.includes("BLOCKED - DO NOT RUN") && hash(text) === target.normalizedSha256,
      `identity, draft or hash mismatch for ${target.path}`);
    return {...target, id, original, done, position:i+1};
  });
  // DE: Die exakte Vorwärtsfolge schließt Zyklen aus. 6→7 gibt nur die Leserichtung vor.
  // EN: Exact forward edges preclude cycles. 6→7 affects display order only.
  const key = e => JSON.stringify([e.from,e.to,e.kind,e.binding]);
  const expected = [...hard,[6,7]].map(([from,to],i) => key({
    from:members[from-1].path, to:members[to-1].path,
    kind:i < hard.length ? "HardCompletionGate" : "PreferredSerialOrder", binding:i < hard.length
  }));
  requireThat(same(manifest.roots,[members[0].path]) &&
    same(manifest.dependencies.map(key).sort(),expected.sort()), "unknown edge, cycle or wrong binding");
  for (const [from,to] of hard) {
    requireThat(members[from-1].done || ["Pending","Blocked"].includes(members[to-1].status),
      `incomplete prerequisite TVR0${from} for TVR0${to}`);
  }
  const next = members.filter(t => ["Eligible","Active"].includes(t.status));
  const complete = members.every(t => t.done);
  requireThat(complete ? manifest.status === "Completed" && next.length === 0 :
    next.length === 1 && ["Ready","Active"].includes(manifest.status) &&
    (next[0].status !== "Active" || manifest.status === "Active"), "invalid series lifecycle");
  const reviewed = checkReview(root, manifest);
  requireThat(reviewed || !members.some(t => t.status === "Active"), "active target lacks current review");
  return {members, manifest, reviewed, next:next[0], file};
}

export function nextStep({next, reviewed, pending}) {
  if (pending) return "Dritte Fassung zur Freigabe vorbereiten · Veröffentlichung gesperrt / Prepare third draft for approval · Publication blocked";
  if (!next) return `Folgeauftrag prüfen / Review follow-up: ${followUp}`;
  const action = !reviewed ? "Serienprüfung erforderlich / Series review required" :
    next.status === "Active" ? "In Arbeit / In progress" : "Separaten Auftrag prüfen / Check separate authority";
  return `${action} · TVR0${next.position} · ${next.path}`;
}

export function projectOrder(model, historicalOrder) {
  if (model.pending) return draftOrder(model,historicalOrder);
  const rows = model.members.map(t => {
    const deps = model.manifest.dependencies.filter(e => e.to === t.path && e.binding)
      .map(e => "TVR0"+model.members.find(m => m.path === e.from).position);
    return `| TVR0${t.position} | [${path.posix.basename(t.path)}](${t.path}) | ${t.status} | ${deps.join(", ") || "—"} |`;
  });
  return [
    "# TuiVision · Reihenfolge / Processing order", "",
    `[Manifest](${model.file}) · ${nextStep(model)}`, "",
    "| Etappe / Stage | Lastenheft / Intake | Status | Voraussetzung / Requires |",
    "| --- | --- | --- | --- |", ...rows, "",
    "TVR06 vor TVR07 ist eine Empfehlung. Diese Ansicht startet keinen Lauf.",
    "TVR06 before TVR07 is a preference. This view never starts a run.", "",
    `Offen und nachrangig / Open follow-up: [${path.posix.basename(followUp)}](${followUp})`, "",
    "## Abgeschlossene Serie / Completed series", "",
    historicalOrder.replace(/^# /,"### ")
  ].join("\n");
}

export function projectIndex(model, index) {
  const marker = ">>> NAECHSTER SCHRITT <<<";
  const end = "## Bisherige Delivery";
  requireThat(index.split(marker).length === 2 && index.split(end).length === 2 && index.indexOf(end) > index.indexOf(marker),
    "missing or ambiguous priority section");
  return index.slice(0,index.indexOf(marker)) + [
    marker, nextStep(model), "", model.pending ? `[Serienvorschlag / Series proposal](${model.file})` :
      `[Serienmanifest / Series manifest](${model.file})`, "",
    ...(model.pending ? [
      "Die acht Lastenhefte haben Vorrang. Sie bleiben bis zur gesonderten Freigabe inaktiv.",
      "The eight intakes take priority and remain inactive until separate approval.", "", ""
    ] : [
    "Die neue Reihe hat Vorrang. Ein Feature benötigt einen eigenen Auftrag.",
    "The new series takes priority. Each feature needs separate authority.", "", ""
    ])
  ].join("\n") + index.slice(index.indexOf(end));
}
