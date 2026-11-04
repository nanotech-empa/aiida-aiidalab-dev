# QE and BandUPpy Unfolding

- **Status:** AQE 5 base merged; BandUPpy #208 needs refresh/conflict and coverage resolution. App-level AQE 5 unfolding and production scaling remain open.
- **Last updated:** 2026-11-04
- **Current verification:** 2026-11-04 for the scoped source/PR/release continuation below; numerical and browser evidence retain their own dated source and limits.
- **Last verified:** 2026-10-12 for #216 merge and #208 current head/base/conflict/CI; September 23 implementation and scientific evidence retains its dated scope.
- **Related topics:** [platform](aiida-aiidalab-platform.md), [spin systems](spin-polarized-systems.md)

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
