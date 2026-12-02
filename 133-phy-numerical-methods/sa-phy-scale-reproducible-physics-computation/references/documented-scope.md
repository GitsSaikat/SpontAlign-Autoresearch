# Documented scope

scale physical calculations without changing scientific semantics.

Start with the scientific question and the smallest useful result. Select exact definitions from [the source-use record](source-use.json). For a software operation, read its retained signature, parameters, return values and conventions before writing a call. For analysis, write the actual equations and assumptions, then test a known-answer case. Use context sources for interpretation and provenance records for attribution. Keep the result within the selected definition and the observed evidence.

Read [the bundled definition units](documented-definitions.json) for these exact locations.

## Definitions to inspect

- `h5py:4` — docs/high/dataset.rst; retained lines 2243–3022.
- `h5py:6` — h5py/_hl/dataset.py; retained lines 6923–8231.
- `xarray:13` — xarray/tests/backends/test_netCDF4.py; retained lines 3770–4399.
- `xarray:18` — xarray/core/dask_array_expr.py; retained lines 3132–3441.
- `dask:4` — docs/source/array.rst; retained lines 601–735.
- `dask:5` — dask/array/ma.py; retained lines 3720–3957.
- `mpi4py:8` — demo/reductions/reductions.py; retained lines 149–278.
- `numba:12` — docs/source/user/parallel.rst; retained lines 2299–3033.
- `numba:14` — numba/np/ufunc/parallel.py; retained lines 4271–5041.

Choose the operation actually defined at these locations, then use the workflow to design its scientific test.

## Context to read

- `mpi4py:7` — demo/reductions/runtests.sh.
