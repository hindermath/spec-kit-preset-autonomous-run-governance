
## Autonomous Spec Kit Runs

Before a positive delivery gate, validate the explicit intended delivery set,
including named untracked files, without staging or mutation. A routed phase is
`Completed` only when exit code and structured semantic result agree. New merge
decisions require schema-2.0 `PreMerge` evidence and a separate causal
`PostMerge` snapshot; legacy schema 1.0 is audit-only.
Historical trailing whitespace requires current explicit authority for one
exact intended path and unchanged raw SHA-256; all drift fails closed.

- Treat intake review as `N/A` unless the optional preset and project policy
  activate it. When active, require a current accepted result before feature
  creation and retain its hash in autonomous state.

- Use the installed `speckit.autonomous` command for a fully delegated feature.
- Use `speckit.autonomous-status` for read-only inspection,
  `speckit.autonomous-stop` for a graceful safe-boundary pause, and
  `speckit.autonomous-resume` for an explicitly paused run. Do not resume
  `PausedByUser` through the general command.
- Determine `LocalImplementation`, `PublishPR`, or `MergeAndSync` from explicit
  current authority. General autonomy grants no remote or bypass permission.
- Iterate optional stages to convergence, establish evidence before edits, prove
  a vertical slice, serialize shared writers, and protect accepted scope.
- Require exact evidence paths for remote tasks. Keep unavailable reviewers and
  non-triggered checks explicit rather than treating them as passes.
- One mutable validation-token transition covers one explicit invocation.
- Pass repository roots explicitly to helpers and require clean exit, output,
  and error channels.
- Do not infer that Markdown, status, or evidence changes are test-free. Search
  for executable validators that consume changed paths, markers, schemas, or
  state values before skipping tests.
- Validate the exact intended commit candidate. `git diff --check` does not
  inspect untracked files; stage only intended paths, then run the delivery-set
  validator in staged mode with every staged path named explicitly. Repeat any
  approved path/hash allowance so the index bytes are checked. Preserve
  unrelated work and restore the prior index in local-only mode.
- Treat a green check as evidence only for the commands it executed. Map each
  acceptance gate to its workflow, job, runner or platform, and command before
  merge. Missing technical scope blocks merge; bypass grants no proof.
- Declare acceptance gates in the reviewed requirements JSON before
  implementation. Before merge, derive commands and runners from workflow
  definitions or logs, create temporary exact-head evidence, and run the
  installed validator through `bash <validator.sh>` or
  `pwsh -NoProfile -File <validator.ps1>` because installers may not preserve
  executable mode bits. Missing or token-mismatched rows fail closed; validator
  success grants no remote authority.
- Keep the exact-head provider snapshot temporary. Committing it before merge
  creates a new head and self-invalidates the proof; use causal closeout for a
  durable post-delivery record.
- Use a causal closeout only for self-invalidating current-head or post-merge
  facts, and keep it single-commit-capable without recursive self-reference.
- Create no empty feature, retrospective, or closeout pull request.
- Run the retrospective command after delivery and promote only portable rules.
- Keep the feature-local run-state index validated at phase boundaries. Recheck
  current authority and uncertain operations after every interruption; recorded
  delivery mode is evidence, not permission.
- Resolve command roles from every active preset `model-routing.json`; when
  roles overlap, apply the strongest applicable role. Keep concrete provider
  and model identifiers only in local runner profiles.
- Switch models only by completing and hashing one phase, persisting its
  metadata, and starting a new process for the dependent phase. Never switch a
  live process in place.
- Fail closed when a required profile, model, reasoning effort, executable, or
  preflight is missing or invalid. Execute `script-only` phases directly and do
  not disguise them as model work.
- Treat a generated `Deliver` heading as an orchestration label only. Persist
  the canonical machine-state stage `Publish`, `Review`, or `MergeAndSync` for
  remote closeout and validate the transition; `Deliver` is not a state value.
- After preset or governance drift, compare current mandatory correctness,
  security, permission, and evidence-integrity rules with accepted Plan, Tasks,
  and checklists. Minimally add an applicable missing rule and rerun Analyze;
  preserve scope and do not rewrite accepted artifacts for efficiency-only
  guidance.
- Before Specify and again before implementation, read the accepted project's
  learner and accessibility policy. Preserve its declared audience, language
  order, CEFR target, first-use terminology, prior-knowledge boundary, and
  text-first dependency/status/decision rules in Spec, Plan, Tasks, evidence,
  documentation, and retrospective. Installation of this preset does not
  invent a project-specific audience.

## Dokumentation / Documentation

Für jedes Feature bei der Planung und am fertigen Diff die Dokumentation prüfen. Ohne aktuellen Nachweis kein Abschluss. Review documentation for every feature during planning and at final diff. Require current evidence for completion.

`specs/<feature>/documentation-impact.json` · `documentationImpact` · `Verified`
