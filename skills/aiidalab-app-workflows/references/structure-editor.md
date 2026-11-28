# Edit a structure in an installed app

For structure-editor help, read the active app guide and the shared chat's
`structure_editor_guide`. ORCA, PythTB and the Surfaces/Nanoribbons structure
managers can expose the same inspect/preview/apply/undo contract. Current tool
schemas establish access; abstract spin-model and postprocessing pages do not
necessarily own an atomistic editor. Instructions alone do not change a structure.

Read one-based atom indices, Cartesian coordinates, selection and distance-based
neighbors before editing. Clarify an ambiguous attachment site and the chemical
meaning of CH2. Making an existing CH into CH2 normally adds one H to that carbon;
adding the native Methylene =CH2 template adds a carbon and two H. A periodic
image neighbor is not a dangling termination. Distance-based neighbors do not
establish bond order, hybridization, charge or spin. Hydrogenation of an aromatic
edge may change the pi model and planarity and needs that physical choice.

The native editor uses an action vector, a separate pivot and an angle in degrees
for rotations. Select the complete moving fragment including hydrogens. Defining
points “From selection” may clear the selection; reselect the moving atoms before
Rotate. To change elements leave the group selector empty, choose the element and
use Modify selected. Add to selected uses native covalent radii unless an explicit
length override was chosen. Never use the functional-group Modify operation as a
general hydrogen-count setter; it can append H while retaining existing H.

Preserve native group distances and angles. An attachment vector alone leaves the
group's azimuth arbitrary. For a CH2 group on a GNR in XY, the H-H direction can
follow Z, with H on opposite sides of the sheet. The shared preview orients a
rigid two-H template using the actual local heavy-atom plane normal when defined;
an explicit pair direction and additional torsion are available. A tilted sheet
uses its own normal. Inspect the reported reference and geometry; an undefined
plane needs an explicit choice, not a global-Z assumption. The native template
catalog and manual editor controls remain unchanged by this chat integration.

Preview first, inspect actual formula, indices, distances/orientation and contact
warnings, apply to the unchanged revision and read back the modified atoms. Undo
is limited to the last unchanged draft. Chemical edits require a fresh scientific
review, including charge/spin. These tools run no optimization/calculation,
store no nodes and publish nothing. Never alter an immutable source structure.
