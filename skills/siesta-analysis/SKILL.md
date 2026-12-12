---
name: siesta-analysis
description: Continue an existing SIESTA calculation in AiiDAlab to open or compute PDOS, fat bands or STM, choosing between saved data, Hamiltonian projection and a new single-point SCF.
---

Start from the successful electronic WorkChain's UUID. Several calculations can share the same structure with different spin states, bases, meshes or pseudopotentials. Verify which calculation produced the intended final geometry and electronic state. Route `open_app` to the SIESTA `pdos`, `bands` or `stm` workflow with that UUID, then follow **Open selected SIESTA result**. With no source selected, use Calculation History. Read the displayed UUID and analysis from `app_get_state`.

Set the requested observable and use **Check availability**. The app checks retrieved files, the source work directory and linked continuations. Open a matching saved result directly. If an equivalent calculation is active, give its identifier. Distinguish an unreachable computer from a confirmed missing file before proposing an SCF.

- **PDOS.** Check the energy interval relative to the Fermi energy, broadening and k mesh. Reuse a covering result and choose sites/orbitals in the viewer. A compatible saved HSX supports a scheduled projection for unpolarized or collinear spin. If necessary the app offers a fixed-geometry single point and reports whether a compatible DM is available.
- **Fat bands.** Specify the path in fractional reciprocal coordinates and the band range. A matching archived projection can reopen directly. An unfolded HSX can serve additional paths. A Γ-folded Hamiltonian requires a single-point SCF to write an unfolded one. Site/orbital marker weights are signed Mulliken contributions.
- **STM.** Check the integrated LDOS window in eV relative to the Fermi energy. Reopen a matching LDOS from the archive or work directory. A different window may require a new SCF. Check the slab orientation and vacuum direction before interpreting a map. The viewer supports scalar and collinear LDOS for slabs parallel to xy.

Tell the researcher which result or file is available, which action the app actually offers and whether it will run another job. Use the native continuation button for any requested submission. Record the resulting process UUID separately from the source UUID.
