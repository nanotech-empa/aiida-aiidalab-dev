# Resolve openBIS identifiers and queries

- Distinguish a collection/experiment permID from its project and space codes. A UI may return a collection permID, but an openBIS object `space` field normally needs the resolved space code. Resolve the collection first instead of passing its permID as a space identifier.
- Prefer direct permID lookup, direct property access, and server-side `where` filters. Avoid loading the full inventory and issuing one detail request per object or type; use bulk/DataFrame-style retrieval when profiling shows repeated calls dominate startup.
- A pyBIS collection can expose a populated `Things.df` while iteration still
  constructs lazy wrappers whose properties, projects, or registrators trigger
  one remote request per item. Request every display field explicitly with
  `props=[...]`, consume `.df` directly when available, and retain a tested
  object-iteration fallback only for compatible clients without the frame.
  Defer inventories that belong only to an inactive UI mode until that mode is
  selected, cache the result for repeated switches, and verify live counts and
  human-readable labels after the optimization.
- Normalize relationship/property values at the pyBIS boundary because a linked value may arrive as an object, mapping, string, or sequence depending on API path and version.
- pyBIS can interpret ordinary attribute assignment on an openBIS entity as a server-property update. For a strictly client-only marker, use `object.__setattr__` narrowly and cover the behavior with a regression test.
