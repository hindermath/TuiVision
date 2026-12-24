#!/usr/bin/env node
import assert from "node:assert/strict";
import {createHash,randomUUID} from "node:crypto";
import {execFileSync} from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import {projectSeries, series, followUp, history, nextStep, draftRoot as draft} from "../requirements-intake-series.mjs";
import {validate} from "../validate-requirements-intake-alignment.mjs";

// DE: Ausschließlich temporäre Testdaten. Die Entwürfe bleiben gesperrt.
// EN: Synthetic records only in a temporary directory. Drafts remain blocked.
const source = process.cwd();
// DE: Die geprüfte zweite Fassung bewahrt die historische Policy und Vorlagen.
// EN: The reviewed second edition retains the historical policy and templates.
const previous = "specs/intake-authoring-operations/0dc67322-b03f-406b-8234-4ac8a6fd6f32";
const candidates = previous+"/governance-candidates";
const root = fs.mkdtempSync(path.join(os.tmpdir(),"tui-series-"));
const file = name => path.join(root,name);
const read = name => fs.readFileSync(file(name),"utf8");
const json = name => JSON.parse(read(name));
const hash = name => createHash("sha256").update(read(name).replace(/\r\n?/g,"\n")).digest("hex");
function write(name,value) {
  fs.mkdirSync(path.dirname(file(name)),{recursive:true});
  fs.writeFileSync(file(name),typeof value === "string" ? value : JSON.stringify(value,null,2)+"\n");
}
function copy(name,target=name) {
  fs.cpSync(path.join(source,name),file(target),{recursive:true,filter:src=>{
    const rel = path.relative(source,src).split(path.sep).join("/");
    // Keep this synthetic lifecycle independent of any later real publication.
    if (rel === series || /^requirements\/intakes\/(active|archive)\/Lastenheft_Tvision-/.test(rel)) return false;
    assert.ok(!fs.lstatSync(src).isSymbolicLink(),"unexpected link in test input");
    if (/^specs\/intake-authoring-receipts\/[^/]+\.json$/.test(rel)) {
      return JSON.parse(fs.readFileSync(src,"utf8")).series.manifestPath !== manifestFile;
    }
    return true;
  }});
}
const run = (script,...args) => execFileSync(process.execPath,[path.join(source,"scripts",script+".mjs"),...args],
  {cwd:root,encoding:"utf8",stdio:"pipe"});
let negatives = 0;
const config = "requirements/intake-governance-config.json";
const manifestFile = series+"/manifest.json";
const receiptFile = series+"/receipt.json";
const resultFile = series+"/intake-review-result.json";
const requestFile = series+"/intake-review-request.json";
function reject(name,mutate,expected) {
  const saved = read(name);
  const oldReceipt = read(receiptFile);
  try {
    const data = json(name);
    mutate(data);
    write(name,data);
    if (name === manifestFile) bindReceipt();
    assert.throws(() => projectSeries(root),expected);
    negatives++;
  } finally {
    write(name,saved);
    write(receiptFile,oldReceipt);
  }
}
// DE: Das portable Preset löst Archivpfade über genau ein Manifest auf.
// EN: Check unchanged historical receipts with their original manifest and policy.
function validateHistory() {
  const receipts = "specs/intake-authoring-receipts";
  const policy = "requirements/source-reference-policy.json";
  copy(previous+"/historical-source-reference-policy.json",policy);
  assert.equal(hash(policy),"111944d23076ab7dc93e7c396d76aff291b6f52c153c3c495bbca70a1f6a70e7");
  const original = json(config);
  original.collections.seriesManifest = history;
  for (const key of ["pendingSeries","projectSchemaVersion","historicalSeriesManifests","openFollowUpIntakes","priorityPolicy"]) {
    delete original[key];
  }
  write(config,original);
  copy("Pflichtenheft.md");
  copy("specs/030-tv203-magiblot-evolution-audit/pr-evidence.md");
  const scripts = path.join(source,".specify/presets/intake-authoring-governance/scripts");
  const validator = path.join(scripts,"validate-intake-authoring-receipt");
  const files = fs.readdirSync(file(receipts)).filter(n=>n.endsWith(".json") &&
    (json(receipts+"/"+n).series.manifestPath === history || n === "Lastenheft_Example-Portfolio-Closure.receipt.json"));
  assert.equal(files.length,10);
  // Only the preset's git cat-file calls need the original object database.
  const env = {...process.env,GIT_DIR:execFileSync("git",["rev-parse","--absolute-git-dir"],{encoding:"utf8"}).trim()};
  for (const name of files) {
    const rel = receipts+"/"+name;
    const bash = execFileSync("bash",[validator+".sh","--receipt",rel,"--repo",root],{cwd:root,encoding:"utf8",env});
    const ps = execFileSync("pwsh",["-NoProfile","-File",validator+".ps1","-Receipt",rel,"-Repo",root],
      {cwd:root,encoding:"utf8",env});
    assert.equal(bash.trim(),ps.trim());
  }
}
// DE: Die Freigabe der Governance darf keinen der acht Entwürfe freischalten.
// EN: Governance approval must leave all eight proposals inactive.
function validatePending() {
  if (!json(config).pendingSeries) return;
  copy("Pflichtenheft.md");
  copy(draft);
  const model = projectSeries(root);
  assert.equal(model.pending,true);
  assert.equal(model.drafts.length,8);
  assert.equal(model.next,undefined);
  assert.deepEqual(model.members,[]);
  assert.equal(json(config).collections.seriesManifest,history);
  assert.match(nextStep(model),/Publication blocked/);
  const render = "render-requirements-intake-governance";
  run(render,"--check");
  const snapshots = [history,config,"Pflichtenheft.md","Lastenheft_Abarbeitungsreihenfolge.md",model.file];
  const before = snapshots.map(hash);
  run(render,"--write");
  assert.deepEqual(snapshots.map(hash),before);
  assert.deepEqual(validate({root}),[]);
  const member=json(model.file).members[0];
  const cases=[
    [config,x=>x.collections.seriesManifest=manifestFile,/invalid series/],
    [config,x=>x.pendingSeries.publicationApproved=true,/unpublished/],
    [config,x=>x.pendingSeries.proposal="../invalid",/unpublished/],
    [config,x=>x.pendingSeries.normalizedSha256="0".repeat(64),/proposal/],
    [draft+"/operation.json",x=>x.approval.approved=true,/approval/],
    [draft+"/conformance-inventory.json",x=>x.pilotSources.pop(),/supporting evidence/],
    [member.receiptPath,x=>x.promptState="Ready",/draft mismatch/],
    [member.receiptPath,x=>x.publicationApproved=true,/draft mismatch/]
  ];
  for (const [name,mutate,expected] of cases) {
    const saved=read(name);
    const data=json(name);
    mutate(data);
    write(name,data);
    assert.throws(()=>projectSeries(root),expected);
    write(name,saved);
  }
  // DE: Auch bei neu berechneten Prüfsummen bleiben die Entscheidungen getrennt.
  // EN: Even with refreshed hashes, module approval and shell scope are distinct.
  const decisions = [
    x=>x.approved=true,
    x=>x.shell.scope="Proposed",
    x=>x.shell.fallback.NativeWindows="bash"
  ];
  for (const change of decisions) {
    const files=[draft+"/proposal.json",draft+"/operation.json",model.file,config];
    const saved=files.map(read);
    const [plan,operation,proposal,settings]=files.map(json);
    change(plan.moduleSelection);
    write(files[0],plan);
    operation.proposalNormalizedSha256=proposal.proposalNormalizedSha256=hash(files[0]);
    write(files[1],operation);
    write(files[2],proposal);
    settings.pendingSeries.normalizedSha256=hash(files[2]);
    write(config,settings);
    assert.throws(()=>projectSeries(root),/supporting evidence/);
    files.forEach((name,i)=>write(name,saved[i]));
  }
  for (const name of [member.intendedTarget,manifestFile,receiptFile]) {
    assert.ok(!fs.existsSync(file(name)));
    write(name,"unexpected publication");
    assert.throws(()=>projectSeries(root),/unpublished/);
    fs.unlinkSync(file(name));
  }
  assert.deepEqual(snapshots.map(hash),before);
  console.log(`PASS: pending series, 8 blocked drafts, ${cases.length+decisions.length+3} rejected mutations, stable views`);
}


function bindReceipt() {
  const receipt = json(receiptFile);
  receipt.manifest.normalizedSha256 = hash(manifestFile);
  write(receiptFile,receipt);
}
try {
  for (const name of ["requirements","specs/intake-authoring-receipts","specs/intake-review-history",
    "specs/intake-review-result.json","specs/requirements-reconciliation-20260726",
    "scripts/tests/linked-intake-evidence",".specify/feature.json","Lastenheft_Abarbeitungsreihenfolge.md"]) {
    if (fs.existsSync(name)) copy(name);
  }
  for (const name of fs.readdirSync("specs").filter(n => /^0(3[7-9]|4[0-7])-/.test(n))) copy("specs/"+name);
  write(".specify/feature.json",{feature_directory:"specs/047-evidence-quality-audit"});
  validatePending();
  validateHistory();
  process.stdout.write(run("tests/requirements-intake-alignment-tests"));
  for (const name of [config,"requirements/source-reference-policy.json","requirements/tvision-conformance-inventory.json","requirements/tvision-conformance-profile.json"]) {
    copy(candidates+"/"+name,name);
  }
  copy(candidates+"/Pflichtenheft.candidate.md","Pflichtenheft.md");
  const operation = JSON.parse(fs.readFileSync(draft+"/operation.json"));
  assert.equal(operation.status,"Proposed");
  assert.equal(operation.approval.approved,false);
  const proposal = JSON.parse(fs.readFileSync(draft+"/series-proposal.json"));
  const mapping = new Map(proposal.members.map(m => [m.intakeId,m.intendedTarget]));
  const targets = proposal.members.map((m,i) => {
    const body = fs.readFileSync(m.path,"utf8");
    assert.ok(body.includes("BLOCKED - DO NOT RUN"));
    assert.equal(createHash("sha256").update(body).digest("hex"),m.normalizedSha256);
    write(m.intendedTarget,`# Test TVR0${i+1}\n**Intake-ID:** ${m.intakeId}\n**Status:** ReadyForReview\n`);
    const target = {path:m.intendedTarget,normalizedSha256:hash(m.intendedTarget)};
    write(`specs/intake-authoring-receipts/test-${i}.json`,{
      schemaVersion:"2.0",documentType:"IntakeReceipt",status:"ReadyForReview",
      receiptId:randomUUID(), intakeId:m.intakeId,target,
      series:{seriesId:proposal.seriesId,manifestPath:manifestFile,order:i+1,role:m.role}
    });
    return {...target,role:i ? "OrderedMember" : "Primary",status:i ? "Pending" : "Eligible"};
  });
  const manifest = {schemaVersion:"1.0",documentType:"IntakeSeriesManifest",seriesId:proposal.seriesId,
    policy:"fixture",title:"Test",status:"Ready",orderedTargets:targets,roots:proposal.roots.map(id=>mapping.get(id)),
    dependencies:proposal.edges.map(({from,to,kind,binding})=>({from:mapping.get(from),to:mapping.get(to),kind,binding}))};
  write(manifestFile,manifest);
  write(receiptFile,{schemaVersion:"1.0",documentType:"IntakeSeriesReceipt",receiptId:randomUUID(),
    status:"Ready",seriesId:manifest.seriesId,manifest:{path:manifestFile},supersedes:{},
    operation:{type:"Create",operationId:randomUUID(),authorityEvidence:"isolated test"}});
  bindReceipt();
  const old = hash(history);
  const before = hash("specs/requirements-reconciliation-20260726/migration-proposal.json");
  assert.match(nextStep(projectSeries(root)),/Series review required.*TVR01/);
  const render = "render-requirements-intake-governance";
  run(render,"--write");
  run(render,"--check");
  run("reconcile-requirements-intakes","--write");
  assert.equal(hash(history),old);
  assert.equal(hash("specs/requirements-reconciliation-20260726/migration-proposal.json"),before);
  assert.deepEqual(validate({root}),[]);
  assert.ok(read("Lastenheft_Abarbeitungsreihenfolge.md").includes(followUp));
  assert.match(read("Pflichtenheft.md"),/>>> NAECHSTER SCHRITT <<<\n.*TVR01/);
  for (const preset of ["authoring","review","sequencing"]) {
    const scripts = path.join(source,".specify/presets/intake-"+preset+"-governance/scripts");
    execFileSync(process.platform==="win32"?"python":"python3",[path.join(scripts,"validate-intake-governance-config.py"),
      "--config",file(config),"--repo",root],{cwd:root});
  }
  for (const kind of ["manifest","receipt"]) {
    const validator = path.join(source,".specify/presets/intake-sequencing-governance/scripts/validate-intake-series-"+kind+".ps1");
    execFileSync("pwsh",["-NoProfile","-File",validator,"-File",series+"/"+kind+".json","-Repo",root],{cwd:root});
  }
  reject(config,x=>x.openFollowUpIntakes=[],/follow-up/);
  reject(config,x=>x.historicalSeriesManifests=[],/history/);
  reject(config,x=>x.collections.seriesManifest="../manifest.json",/invalid series/);
  reject(history,x=>x.status="Active",/reopened/);
  reject(receiptFile,x=>x.manifest.normalizedSha256="0".repeat(64),/receipt drift/);
  reject(manifestFile,x=>x.seriesId=randomUUID(),/unknown series/);
  reject(manifestFile,x=>x.orderedTargets[1].intakeId=randomUUID(),/identity/);
  reject(manifestFile,x=>x.orderedTargets[1].normalizedSha256="a".repeat(64),/hash mismatch/);
  reject(manifestFile,x=>x.orderedTargets[1].path="../invalid",/unknown target/);
  reject(manifestFile,x=>x.dependencies[0].from=targets[7].path,/cycle/);
  reject(manifestFile,x=>x.dependencies[8].binding=true,/binding/);
  reject(manifestFile,x=>x.orderedTargets[3].status="Eligible",/prerequisite/);
  reject(manifestFile,x=>x.orderedTargets[0].status="Completed",/lifecycle/);
  reject(manifestFile,x=>{x.status="Active";x.orderedTargets[0].status="Active";},/lacks current review/);
  reject("requirements/tvision-conformance-inventory.json",x=>x.families[0].ownerStage=9,/inventory drift/);
  const request = {schemaVersion:"1.1",mode:"Series",reviewId:randomUUID(),policy:"fixture",
    targets:targets.map(({path,role})=>({path,role})),series:{orderedTargetPaths:targets.map(t=>t.path),
    roots:manifest.roots,dependencies:manifest.dependencies.map(({from,to,kind})=>({from,to,kind}))}};
  write(requestFile,request);
  write(resultFile,{...request,status:"Ready",targets,requestEvidence:{path:requestFile,normalizedSha256:hash(requestFile)}});
  assert.equal(projectSeries(root).reviewed,true);
  assert.throws(()=>run(render,"--check"),/stale generated/);
  run(render,"--write");
  assert.deepEqual(validate({root}),[]);
  reject(resultFile,x=>x.targets[0].normalizedSha256="c".repeat(64),/review or request/);
  reject(resultFile,x=>x.status="ReadyWithAcceptedRisks",/human risk/);
  reject(requestFile,x=>x.series.dependencies=[],/review or request/);
  fs.unlinkSync(file(resultFile));
  function complete(i) {
    const target=targets[i];
    const archived=target.path.replace("/active/","/archive/").replace(".md",`.10${i}-test.md`);
    fs.renameSync(file(target.path),file(archived));
    const branch = `10${i}-test`;
    write(`specs/${branch}/autonomous-run-state.json`,{status:"Completed",branch,featurePath:`specs/${branch}`,
      acceptedArtifacts:[{path:archived,sha256:hash(archived)}]});
    for (const e of manifest.dependencies) {
      if(e.from===target.path) e.from=archived;
      if(e.to===target.path) e.to=archived;
    }
    target.path=archived;
    target.status="Completed";
  }
  for (let i=0;i<5;i++) complete(i);
  manifest.roots=[targets[0].path];
  targets[6].status="Eligible";
  write(manifestFile,manifest);
  bindReceipt();
  assert.equal(projectSeries(root).next.position,7);
  reject("specs/102-test/autonomous-run-state.json",x=>x.status="Active",/completion evidence/);
  run(render,"--write");
  run(render,"--check");
  assert.deepEqual(validate({root}),[]);
  for (const i of [6,5,7]) complete(i);
  manifest.status="Completed";
  write(manifestFile,manifest);
  bindReceipt();
  assert.match(nextStep(projectSeries(root)),/Review follow-up.*Feature046/);
  run(render,"--write");
  run(render,"--check");
  assert.deepEqual(validate({root}),[]);
  console.log(`PASS: 10 historical receipts in both shells, isolated series, portable presets, priority, review, TVR07 before TVR06, ${negatives} rejected mutations`);
} finally {
  fs.rmSync(root,{recursive:true,force:true});
}
