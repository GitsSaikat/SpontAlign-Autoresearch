# Documented scope

Test whether cupy array operations improve a numerical workload.

Read the selected complete units in [the retained definitions](documented-definitions.json) and match the installed signature, inputs, shapes, units and outputs before adapting an operation. Choose a tiny fixture whose expected result is known. State new analytical derivations and their assumptions explicitly.

## Selected definitions

- `cupy:21` — docs/source/user_guide/memory.rst
- `cupy:24` — examples/stream/cupy_event.py
- `cupy:29` — examples/stream/cupy_kernel.py
- `cupy:33` — examples/stream/map_reduce.py
- `cupy:30` — examples/stream/cupy_memcpy.py
- `cupy:19` — cupy/_binary/elementwise.py

Preserve exact component pins and attribution in [the source-use record](source-use.json). Scientific checks in the workflow determine what the resulting computation can establish.
