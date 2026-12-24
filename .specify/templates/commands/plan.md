# Command Template: `/speckit.plan`

Use this command to produce an implementation plan from an approved specification.

## Required Actions

1. Populate technical context with real stack details.
2. Execute the Constitution Check gates explicitly:
   - branching and PR flow
   - .NET 10 + C# 14.0 toolchain alignment
   - architecture/layer boundaries
   - iSAQB/arc42 architecture evidence under `docs/architecture/`
   - bilingual CEFR B2 documentation scope
   - XML documentation + DocFX regeneration scope
   - Red-Green-Refactor testing scope
   - coverage gate (`>=70%` minimum, `>=80%` target)
   - NuGet dependency currency and pinning exceptions
   - serialization/data conventions
3. Document concrete project structure for this feature.
4. Record justified exceptions in Complexity Tracking.
5. Complete the Autonomous Execution Contract with delivery authority,
   evidence-first setup, one representative vertical slice, convergence gates,
   shared single-writer files, trigger-based validation, scope firewall, and
   remote closeout when delegated.

<!-- source-reference-policy:begin -->
6. Apply the source-reference policy when history or modernization is material:
   current TuiVision contracts are normative; inspect `magiblot/tvision` first
   at commit `af3a4295a88502aef39fc7e2b238c7d078d34688`, tree
   `54d17f6848523c81c0225273e05324f6a201095c`, as a non-normative modern
   design reference; then inspect historical and material consumer sources.
   Record exactly `AdoptModernization`, `PreserveHistoricalIntent`,
   `IntentionalTuiVisionDeviation`, or `N/A`. Source rank alone never resolves
   conflicts. Keep external sources uncopied and record
   `MultipartNotRepositoryWideMIT`. Apply this `Prospective`; re-evaluate only
   for a changed contract, new approved pin, or materially new consumer
   evidence. Moving branches are not evidence.

### TuiVision-Konformitätsprofil / TuiVision conformance profile

Das Profil `requirements/tvision-conformance-profile.json` überführt ausgewählte
Verhaltens-, Komponenten- und API-Verträge des freigegebenen Pins in eigene
TuiVision-Anforderungen. Der externe Quellbestand bleibt als Ganzes nicht normativ.
Geänderte Produktverträge lösen eine Neubewertung bisher akzeptierter Abweichungen
im betroffenen Umfang aus. Begründete C#-Anpassungen bleiben möglich.

The profile imports selected pinned behavior, component, and API contracts as
TuiVision requirements without making all upstream source normative. Changed
product contracts trigger reassessment of earlier deviations in the affected
scope. Justified C# adaptations remain possible.

DE: Terminal.Gui v2.6.0 (Commit `5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118`,
Tree `15570a1bea3ac58f7d97ea0cba977bcca15e29c5`) dient dem technischen Vergleich der
.NET-Plattformanbindung. Treiberwahl und Größenwechsel am Zielhost belegen.
Audit 029 zu v1.9.0 bleibt historisch. Keine Übernahme als Produkt-API oder Laufzeitabhängigkeit.

EN: Use the pinned Terminal.Gui v2.6.0 revision for .NET platform comparison.
Verify driver selection and resize on each target host. Keep audit 029 on v1.9.0
as history. This does not import a product API or a runtime dependency.
<!-- source-reference-policy:end -->

## Validation Checklist

- No gate is left unresolved without rationale.
- Test, coverage, dependency, and documentation impacts are planned before implementation.
- Architecture evidence and justified `N/A` decisions are planned before implementation.
- Evidence exists before implementation and each iterative stage has a measurable stop condition.
