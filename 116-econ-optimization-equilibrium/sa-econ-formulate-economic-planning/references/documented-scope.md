# Documented scope

translate economic allocation problems into testable optimization models.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pyomo-0005` — constraints.rst; retained lines 743–786.
- `pyomo-0006` — objectives.rst; retained lines 792–835.
- `jump-0005` — nonlinear.md; retained lines 688–1622.
- `gamspy-0002` — README.md; retained lines 59–176.
- `gamspy-0006` — debugging.rst; retained lines 267–632.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `jump-0006` — objective.md.
