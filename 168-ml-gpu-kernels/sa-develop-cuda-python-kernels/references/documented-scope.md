# Documented scope

Develop and validate a bounded cuda kernel experiment.

Read the selected complete units in [the retained definitions](documented-definitions.json) and match the installed signature, inputs, shapes, units and outputs before adapting an operation. Choose a tiny fixture whose expected result is known. State new analytical derivations and their assumptions explicitly.

## Selected definitions

- `cuda_python:11` — cuda_core/examples/host_launch.py
- `cuda_python:20` — cuda_core/examples/host_copy.py
- `cuda_python:12` — cuda_core/tests/test_launcher.py
- `cuda_python:7` — cuda_core/tests/test_stream.py
- `cuda_python:8` — cuda_core/tests/test_event.py
- `cuda_python:16` — cuda_core/docs/source/error_handling.rst

Preserve exact component pins and attribution in [the source-use record](source-use.json). Scientific checks in the workflow determine what the resulting computation can establish.
