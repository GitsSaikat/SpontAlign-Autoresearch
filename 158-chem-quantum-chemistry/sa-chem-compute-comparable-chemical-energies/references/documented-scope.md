# Documented scope

compare molecular energies under matched chemical and numerical definitions.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `pyscf:37` — source/user/dft.rst; retained lines 1301–1530.
- `pyscf:39` — source/user/cc.rst; retained lines 1077–1300.
- `psi4:8` — doc/sphinxman/source/scf.rst; retained lines 2371–3697.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `psi4:5` — doc/sphinxman/source/basissets.rst.
- `gaussian:2` — pages/cb92a02a009446c3c4bf5cc96c6acf918f44a69f6bd43220831c03fcf40225da.html.
- `gaussian:8` — pages/557787059b037f1772658c4dba1eb29f1ae3c3427ea0b729c6e9076823556638.html.
- `qchem:3` — pages/2da8058faef48800970750a7256699e4e77b79299cf8a69d91ce7ee4ac980fed.html.
- `qchem:6` — pages/5a2bd53c81e7d71d9ef7260c779b51ff317c69487f7a2d861f6bf2a1f66fd50c.html.
