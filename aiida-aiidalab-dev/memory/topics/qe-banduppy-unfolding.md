# QE and BandUPpy Unfolding

- **Status:** Current owned app and backend canonical; full-path QE 7.5 hBN/reference B05 native/actualGUI/export/reopen passed with explicitly partial high-conduction and convergence scope.
- **Last updated:** 2026-12-02
- **Campaign verification:** 2026-11-14 for the current source/PR/release inventory and recorded November11–14 acceptance. Historical native/GUI evidence keeps its own source fingerprint; this memory update runs no scientific acceptance.
- **Current verification:** 2026-11-04 for the scoped source/PR/release continuation below; numerical and browser evidence retain their own dated source and limits.
- **Last verified:** 2026-10-12 for #216 merge and #208 current head/base/conflict/CI; September 23 implementation and scientific evidence retains its dated scope.
- **Related topics:** [platform](aiida-aiidalab-platform.md), [spin systems](spin-polarized-systems.md)

## December 2: QE postprocessing and upstream review

The [EMPA app release](https://github.com/nanotech-empa/aiidalab-empa-qe-postprocess/releases/tag/v0.1.0)
contains the validation feedback for invalid unfolding submissions. In the
hBN/Si export checks, a fixed-ion precursor supplies its archive without
creating an optimized-geometry result. See the [ELN receipt](eln-openbis.md#december-2-experiment-selection-and-local-acceptance).

The separate upstream [PP Settings change](https://github.com/aiidalab/aiidalab-qe-pp/pull/52)
was still open at `880c9a4` on December 2. The discussed initialization/naming
variant passed two local tests; the published head still needs the review
follow-up. Recheck the bands list after switching the selected structure.
The local reduced-cube-default candidate `4161182` changes the default for new
calculations and preserves explicit choices; it does not implement the
stronger CP2K preview reduction. The Si benchmark retained 36³ versus 9³
points (64× in grid size). The default and the preview accuracy/size policy
are separate upstream decisions. A full original left in the remote work
directory remains available only while that directory exists.

## November 26: opening the upstream QE-PP settings panel

[Upstream QE-PP #52](https://github.com/aiidalab/aiidalab-qe-pp/pull/52) is
still open as of November 27. A structure already selected when PP Settings
opens requires the input-structure handler in `_initial_view()`; the usual
change observer fires only for later selections. The discussed variant
uses `_update_structure_dependent_data()` for the associated bands/NSCF
lookup and menu update. Both local regression cases passed with initialization
and subsequent change. Reviewer agreement in a comment is distinct from
formal approval and merge.

## November 15–18: scientific interpretation and installer ownership

The scientific-assistant chat inspected the saved pristine neutral BN
supercell/reference, including stored arrays and native output. Independent
Fermi zeroing or a manual display shift does not establish doping, and static
unfolding weights plus chosen display broadening do not measure a quasiparticle
lifetime. Rigid reference shifts remain an intentional comparison control.

It also identified native unconverged-eigenvalue warnings despite terminal
exit0. Keep the distinction between a successful functional viewer/reference
comparison and a fully numerically converged quantitative spectrum. This is a
separate interpretation/convergence follow-up; it does not silently cancel the
actual GUI/export evidence below, authorize a rerun or become a new blanket
release blocker. The warning must accompany strong physical claims. Evidence:
`/home/jovyan/work/scientific-chat-20261115/REPORT.md` and its reviewed case
receipts. The earlier draft status was superseded by the [assistant publication audit](aiida-aiidalab-platform.md#november-28-assistant-chat-publication-audit).

Local QE **7.5** installation/registration belongs to the official QE app.
Schema5 setup recognizes its compatible Codes and guides app installation
when absent. Native BandUPpy workers use Agg without changing notebook plotting;
PythonJob remains present for the actual QE-PP consumers. The setup and
catalog subsequently merged. Fresh-instance acceptance is incomplete. See
the [current installer handoff](aiida-aiidalab-platform.md#november-1927-deployment-and-assistant).
No official QE source change, dependency downgrade or new calculation is
performed by this memory update. Later owned CP2K/backend pin/core-floor changes
must be qualified separately from B05's original scientific fingerprint.

## November 13–14: complete current GUI/native route and final hBN overlay

**Supersedes the earlier open 208/app-integration queue for this campaign.** The
qualified EMPA postprocess app main is
`83f771f7ef8bc8fdef4d865e1c00995ef231c4a3` after
[PR #18](https://github.com/nanotech-empa/aiidalab-empa-qe-postprocess/pull/18).
The shared backend is `43577b4b0bafdd449352685311c785420f2e3a39`.
The official QE application itself stays unmodified at v26.11.0 /
`9354723e9e9a6f336beb05b2aab81013a1a1b891`; user authorization covers normal
GUI submissions, not patching/reinstalling that app.

### Reader, provenance and viewer corrections

The first real GUI template
`6e6fd176-013e-42c1-b05b-317011aaa2d5` completed a QE 7.4 occupied-only SCF.
An initial unfolding workflow `b1ec46d9-b410-4594-845c-91e6f04d51ca` then
finished 340 because its reader used the removed `irrep.readfiles` API after
three successful QE stages. Backend
[245](https://github.com/nanotech-empa/aiida-nanotech-empa/pull/245) and the
focused consumers adopted supported `irrep.parsers.espresso` APIs; no dependency
downgrade. GUI recovery `05c4a3b2-357b-4df6-b325-5dc6852f3e15` reused its
existing folded template and ran only folded bands + serial helper, not SCF or
the primitive reference. Native energy/weight checks passed.

App [13](https://github.com/nanotech-empa/aiidalab-empa-qe-postprocess/pull/13)
corrected the viewer's double Fermi subtraction while preserving stored arrays.
[14](https://github.com/nanotech-empa/aiidalab-empa-qe-postprocess/pull/14)
invalidated stale plots/live download links on failed source/window changes.
[15](https://github.com/nanotech-empa/aiidalab-empa-qe-postprocess/pull/15)
added the actual plotting helper. Real browser fat-dot/native-density/smoothed
styles, explicit reference shifts±0.6 eV, exports and fresh reopen passed.
The five-point occupied-only B03/B04 plot was a functional smoke; it was not a
full hBN dispersion and could not be repaired by broadening an empty-state-free
energy window. Carlo explicitly selected a separate meaningful final B05 run.

Rigid reference-energy shift is intentional: it changes primitive-reference
lines only, for example neutral/charged comparisons. Do not remove it or rewrite
unfolded energies as an automatic alignment correction.

### B05 final hBN, submitted through actual GUI

The selected tiny functional recipe was B4N4/eight atoms, supercell vectors
`[5,0,0],[-2.5,4.3301270189222,0],[0,0,15]` Å, neutral nonmagnetic PBE,
SSSP 1.3 efficiency B (3 valence electrons)/N (5 valence electrons) pseudos, 60/480 Ry, QE 7.5. Four MPI × one thread and 1200 s
per QE stage; helper one CPU/thread 1200 s; all stages strictly serial.

- New official-QE-GUI SCF root
  `ab1e9ded-911e-41a1-af3b-f7caa064afab`, native
  `e655a90b-dea7-4664-8a59-177409517362`, finished 0, 29 iterations, 32 electrons,
  16 occupied states, Gamma 1 × 1 × 1. Files were retained; older QE 7.4 data unchanged.
- One companion-GUI dispatch produced root
  `db1807d8-3eb1-46a7-9acd-5038fc944ca0` and exactly four children 0:
  primitive SCF `3382873d-e1a0-4ca6-b074-ab7154f61f17`, primitive bands
  `1e5516cd-a1f4-448f-acc7-f5fc72b4f3a8`, folded bands
  `b073d99c-e5a1-4734-84d5-5c8ca8f8c2c3`, helper
  `7e1b8d2f-4812-4bec-8cb5-82f13e7718b0`. No retries or extra SCF.
- S=diag(2, 2, 1), Γ–K–M–Γ, target 0.1 Å⁻¹. Segment counts 18/10/16 create 44
  stored rows including duplicate K/M joins, i.e. 42 nonduplicated path samples;
  40 unique folded k-points. Primitive reference SCF mesh 2 × 2 × 1.
- PR #18 exposes **QE bands=32** and **Unfold=All computed bands**. Zero preserves
  inheritance; requesting new bands with a template-energy estimate is rejected.
  An energy window never creates empty states. The backend derives 8 reference
  bands via ceil(32/detS), removes nbnd for reference SCF, and passes [0, 32) to
  the helper. 65 app tests and both supported-core CI jobs passed before delivery.

Independent audit passed 15 SCF + 45 workflow/reference + 18 actual-GUI/export
checks. All 1,072 weighted rows are finite/nonnegative. Every occupied primitive
branch matches within 0.000147555 eV; the lowest conduction branch matches within
0.000070266 eV over the whole path, without a fitted shift, below the frozen 0.02 eV
criterion. Source SCF charge/XML/WFN hashes stayed exact; default PwCalculation
parent copying, not symlinking, preserved them. Four ranks were observed, then a
serial helper parent/one batch subprocess; sample maxima are not continuous peaks.

The actual browser displayed all three styles and primitive-reference overlay,
reference hide, threshold/smearing edits, plotting guide and real PNG/SVG downloads.
All 366 visible fat-dot coordinates match stored arrays within 8.31e-7 SVG points.
Manual ±0.6 eV moved only reference lines. A fresh notebook produced byte-identical
PNG, SHA-256 `3c4c05c6c1c83a9a73ffba3bcc28b7a946f02aa26cb6563af8af4d2f4c0ae72c`;
the graph was shown to Carlo. Owned pages/samplers closed, native idle.

### Scientific and publication limits

The 32 lowest supercell bands do not contain all 8 lowest primitive branches at
every q. Forty-two high-reference band/q states are above the local computed
supercell energy ceiling; higher conduction coverage is explicitly partial.
Degenerate subspaces can have weight above 1; partial-path sums were not forced
to unity. This is not a full-BZ sum-rule or kmesh/vacuum/cutoff/gap convergence
study. The coarse SCF Fermi reference lies below the path VBM because it omitsK;
do not confuse the dashed zero with a converged gap midpoint. The finite-path
reference gap 4.16277 eV is not a precision materials prediction.

BandUPpy printed a nonsensical wavefunction-size estimate around 9019240 GB;
actual batched execution succeeded and measured resources, not that estimate,
were recorded. Non-SCF bands XML scf_conv=False does not mean a failed SCF;
normal native eigenvalue/termination evidence applies.

Final case fingerprint 34b614dc/9b96a7a6 remains with its evidence. The later
policy-only 51849a manifest keeps identical source. No more B05 science is pending.
Official releases and the independent fresh-environment rerun remain separate.


## Repository Ownership

- AiiDA CalcJob and WorkChain:
  [`aiida-nanotech-empa#208`](https://github.com/nanotech-empa/aiida-nanotech-empa/pull/208)
- AiiDAlab submission, search, and viewer app:
  [`aiidalab-empa-qe-postprocess`](https://github.com/nanotech-empa/aiidalab-empa-qe-postprocess)
- Core unfolding library:
  [`band-unfolding/banduppy`](https://github.com/band-unfolding/banduppy)

The workflow belongs in `aiida-nanotech-empa`; the app must not perform heavy
unfolding inside the notebook kernel.

## Scientific and Provenance Model

1. The user supplies a finished QE-app bands workflow or bands calculation as a
   local lookup identifier.
2. The workflow uses the QE `RemoteData` as the actual provenance connection.
   The source process UUID may also be stored as an informational `Str`, but it
   is not a substitute for a linked data input.
3. The user defines the primitive reference through a supercell matrix or
   primitive lattice vectors. If vectors are supplied, the app finds the
   nearest integer supercell transform and reports the residual.
4. The user selects a primitive high-symmetry path by labels such as
   `G M K G`. The app shows the available special points for the chosen
   primitive cell.
5. A target reciprocal-space spacing, default approximately `0.1 1/Ang`,
   determines segment-specific point counts. Shorter path segments must contain
   fewer points so spacing remains approximately uniform.
6. A folded-k-point QE bands calculation is submitted first. BandUPpy then reads
   QE wavefunctions, not only `BandsData`, and computes unfolded weights in an
   AiiDA CalcJob.
7. Retrieved arrays are plotted in a separate viewer notebook reached from the
   search table.

For 2D systems a matrix such as `diag(n, n, 1)` is appropriate when the
supercell is repeated only in plane. Empty/nonperiodic rows or columns must be
handled deliberately for lower-dimensional systems rather than interpreted as
an invalid 3D transform.

## Submission and UI Decisions

- Separate validation of the input QE calculation from applying the primitive
  cell and k-path inputs. A validation button above those fields must not imply
  it has validated values that appear later in the form.
- Submitting from the unfolding notebook always submits the complete workflow;
  an extra confirmation checkbox was removed because it created ambiguity.
- Use standard widgets-base code and resource controls for QE and BandUPpy.
- BandUPpy is effectively serial for this implementation. Request one task;
  threads may still be useful for numerical libraries.
- Large jobs use one scheduler job that iterates over k-point batches. The
  default is one folded k-point loaded per batch to limit memory. This is not a
  fan-out of many BandUPpy scheduler jobs.
- Band selection uses the source QE `output_band` and an energy window plus
  margin. A BandUPpy unfolding request without a completed bands output is not
  a supported workflow.
- The search page lists only top-level unfolding WorkChains, not internal QE or
  BandUPpy CalcJobs.

## Reference Primitive Calculation

The workflow can construct an ideal primitive reference from the primitive
vectors and representative atom clusters, then run pristine SCF/bands for
comparison. Cluster-count diagnostics explain choices such as majority species
counts and defect substitutions; they are not chemical formulas for the
supercell.

A charged defect supercell does not imply that the pristine primitive reference
should carry the same total charge. The default reference should generally be
neutral unless the user explicitly requests a charged reference. Because the
energy zeros may differ, the viewer provides an adjustable reference-energy
shift.

Resource requirements for a large defect supercell and a primitive reference
are different. Separate or scaled reference resources remain preferable to
blindly reusing the supercell allocation.

## Viewer Decisions

- Plotting is lightweight post-processing of retrieved arrays; unfolding itself
  runs in AiiDA.
- Support individual spin channels and a combined up/down view.
- Support primitive-reference band lines with an adjustable energy shift.
- Replace repeated output on every plot with one cleared output area.
- Marker plots are useful diagnostics. Weighted-line plots were visually poor.
  The BandUPpy-style spectral-density map is the preferred publication view,
  with controls for energy smearing and bin count.
- Build the density map by smoothing the weighted energy samples on an
  energy/k-path grid; do not connect independently sorted eigenvalue points into
  pseudo-bands. Point-to-point connections create saw-tooth artifacts at
  crossings because band identity and symmetry connectivity are not known.
- The useful diagnostic overlay is the defect-supercell eigenvalue cloud
  (“supercell dots”). Gray states without visible colored unfolded weight are
  not necessarily missing data: localized defect states can have negligible
  projection onto the chosen primitive Bloch character. The original QE-app
  band lines follow special lines of the supercell Brillouin zone and cannot be
  overlaid directly on the primitive path; a folded-line overlay is cluttered
  and redundant with the supercell dots. Both line diagnostics were therefore
  removed from the user-facing viewer.
- Very weak localized defect states can disappear under linear intensity
  scaling; density normalization/intensity controls are required.
- PNG and SVG export are generated from the exact Matplotlib figure shown in
  the viewer. Draft
  [`app PR #3`](https://github.com/nanotech-empa/aiidalab-empa-qe-postprocess/pull/3)
  adds publication controls for figure width/height, rasterization DPI,
  legend visibility, and primitive-reference line width. SVG text remains
  editable (`svg.fonttype = none`); axes, labels, reference lines, and legends
  remain vector, while the dense spectral-density layer is intentionally
  rasterized to keep the file practical.
- Jupyter downloads must use the server file route
  `/files/apps/aiidalab-empa-qe-postprocess/results/...`, not an app-relative
  URL. The latter created empty downloads even though the export file itself
  was valid.

## Validation and Resolved Bugs

Validated on bulk silicon supercells, a large 2D defect calculation, charged
input, and collinear spin-polarized calculations. Both spin channels were
retrieved and displayed.

Resolved during prototype development:

- QE-app may reduce a perfect supercell to a primitive cell; a deliberately
  perturbed atom was used to force the intended supercell test.
- The local BandUPpy 0.3.4 reproduction checkout contained
  `SBZ_kpts_list in None` in `Unfold.unfold()`, which raises when explicit
  k-point arrays are supplied. A one-line local correction to `is None`
  unblocked the prototype. This is not an outstanding upstream bug:
  BandUPpy 1.0.0, released 2026-07-18, already initializes each missing argument
  with independent `is None` checks. Do not open a duplicate PR; test the
  workflow against 1.0.0 before changing its dependency.
- Accordion-like technical output was moved into collapsed details areas.
- The viewer initially showed folded QE CalcJobs as top-level results; search
  was restricted to WorkChains.
- Repeated special-point labels and discontinuities collapsed path segments;
  cumulative path coordinates and explicit segment boundaries were corrected.
- Fixed point counts per segment produced nonuniform spacing; target spacing now
  controls each segment independently.
- Production-scale unfolding exhausted memory when all folded k-points and bands
  were loaded together; k-point batching and band-window selection were added.
- Missing viewer state was eliminated by retrieving the complete mapping and
  plotting dataset as AiiDA outputs rather than relying on notebook-local files.

A configured Daint code named `banduppy-python@daint.alps_lp83` existed on
2026-07-30. Re-check code configuration before reuse.

## Current PR State and Risks

The following September 23 stack snapshot is historical; its pending-#216
merge gate is superseded by the October 12 check below.

[aiida-nanotech-empa#208](https://github.com/nanotech-empa/aiida-nanotech-empa/pull/208)
is now an open, non-draft PR at
`a3e08b8915ddd03adf8520c76a56ef91ec0ea822`, deliberately stacked on
[AQE 5 support PR #216](https://github.com/nanotech-empa/aiida-nanotech-empa/pull/216)
rather than on an alpha integration branch.
nanotech-empa/aiida-nanotech-empa#216 targets `master` at
`42f43da416e5f494e50315f3ebedd670147a99dd`; it must merge first.

The workflow has been updated to released BandUPpy 1.0, Python 3.12.11, AiiDA
2.9.0, and `aiida-quantumespresso` 5.0.0. The dependency is
`banduppy>=1,<2`; the remembered local 0.3.4 source patch is superseded.
Validation passed nine tests, complete entry-point loading, generated-runner
compilation, folded-k-point/mapping generation, and repository pre-commit.
This establishes builder and local implementation compatibility, not a new
production-scale Daint result. The next important check is an app-level
unfolding calculation on the AQE 5 alpha instance.

The app remains split into
[aiidalab-empa-qe-postprocess#2](https://github.com/nanotech-empa/aiidalab-empa-qe-postprocess/pull/2)
for package requirements and stacked
[aiidalab-empa-qe-postprocess#3](https://github.com/nanotech-empa/aiidalab-empa-qe-postprocess/pull/3)
for SVG export controls. Do not move those implementations to the Surfaces
alpha branch. Update their dependency reference only after the canonical
workflow stack is stable.

The exact backend aggregate commit
`1a1ce00bfa62913b2665a357374aa2be759eec8e` combines the current AQE 5
component heads with the existing CP2K preview for integrated testing. It is a
derived alpha source pin, not a merge destination. Closed aggregate
nanotech-empa/aiida-nanotech-empa#217 must not be revived as the implementation PR.

### October 12 release audit

Backend #216 merged September 25 as
`1387956e42c17457c719e83af019fca74d492fe9`. #208 remains open/non-draft at
`a3e08b8915ddd03adf8520c76a56ef91ec0ea822`, now targeting `master`; GitHub
reports conflicts. Its runtime/pre-commit checks pass, but patch/project
coverage fails. The branch predates later split unit/example CI and the
current master packaging state. Refresh its base without reinstating old CI
or undoing merged AQE5 changes. Earlier nine-test results remain local
implementation evidence, not validation against refreshed master.
The [platform release audit](aiida-aiidalab-platform.md#surface-release-and-component-cleanup-audit-2026-10-1112)
records the proposed cross-repository order. No workflow/app merge, new
calculation or release was performed by that audit.

## Open Follow-Ups

- #216 is merged. Refresh and resolve conflicts/coverage in
  nanotech-empa/aiida-nanotech-empa#208 against current master, preserving
  merged AQE5 and newer CI, then complete review.
- Run an app-level AQE 5 unfolding calculation on the alpha instance before
  declaring the migration scientifically exercised end to end.
- Refresh nanotech-empa/aiidalab-empa-qe-postprocess#2 and
  nanotech-empa/aiidalab-empa-qe-postprocess#3 against the stable canonical
  workflow interface,
  preserving their stack order and avoiding integration-branch targets.
- Validate noncollinear/SOC behavior before claiming support.
- Validate Daint production scaling with denser k paths and appropriate band
  windows.
- Decide and expose independent resources for the pristine primitive reference.
- Update `aiidalab-empa-setup` and `aiidalab-alps-files` when Daint
  installation is made production-standard.

## November 4: merged Empa post-processing route

Backend #208/#228 and Empa QE post-processing #2/#3/#5 are merged. This is
`nanotech-empa/aiidalab-empa-qe-postprocess`, a separate app connected to QE,
not permission to alter Edan's main `aiidalab-qe` repository. Packaging and SVG
export are included. For a spin-polarized source, primitive-reference bands
require an explicit magnetic choice: confirmed nonmagnetic or specified
collinear primitive-cell moments/total magnetization. Do not silently use a
nonmagnetic reference or copy the defective supercell's charge/total moment.
Folded calculations retain source spin settings; noncollinear/SOC reference
support is not claimed. The selected primitive cell must admit its magnetic order.

The other Docker instance's saved BandUPpy patch is a preservation artifact on
an older implementation, not automatically a missing upstream change. Compare
current API/heads before porting it. Preserve its dated numerical evidence and
use the [cross-instance routing map](../README.md#work-and-repository-routing).
No new QE submission or final production deployment was performed by this
memory update.

## Update History

- 2026-12-02 — [QE postprocessing and upstream review](#december-2-qe-postprocessing-and-upstream-review).

- **2026-11-27:** Recorded upstream QE-PP settings initialization review and
  reconciled the merged Setup/catalog status.

- **2026-11-18:** Added the separate stored-native eigenvalue-warning/interpretation follow-up and official-QE installer ownership, preserving B05 evidence and intentional reference shifts without new science.

- **2026-11-14:** Current owned app and backend canonical; full-path QE7.5 hBN/reference B05 native/actualGUI/export/reopen passed with explicitly partial high-conduction and convergence scope. Earlier dated science retains its original source identity; no test was rerun by this memory update.

- **2026-11-04:** Superseded the pending backend/app gates with merged explicit-reference-magnetism, packaging and SVG components; retained instance/API and scientific validation boundaries.

- **2026-10-12:** Superseded the pending AQE5 #216 gate with its verified merge;
  recorded #208's master base, unchanged head, conflicts and coverage failures.
  Cross-linked the proposed release cleanup without implying new numerical tests.

- **2026-09-23:** Updated the workflow to BandUPpy 1.0 and AQE 5, recorded
  nanotech-empa/aiida-nanotech-empa#208's canonical stack on
  nanotech-empa/aiida-nanotech-empa#216, nine-test/pre-commit validation, the derived
  alpha-only aggregate boundary, and the pending app-level unfolding test.
- **2026-07-30:** Initial import; repository and CI states re-verified.
- **2026-07-30:** Added the cross-repository NumPy 2/Bokeh note for
  widgets-base #734.
- **2026-07-30:** Corrected the BandUPpy None-guard history against release
  1.0.0 and recorded the spectral-density and diagnostic-overlay design.
- **2026-07-30:** Recorded the tested publication SVG design, viewer/export
  identity, legend and reference-line controls, and the Jupyter download-route
  fix in stacked app PR #3.
