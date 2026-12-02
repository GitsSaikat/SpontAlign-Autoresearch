# Documented scope

Compare documented rl baselines with stable-baselines3.

Read the selected complete units in [the retained definitions](documented-definitions.json) and match the installed signature, inputs, shapes, units and outputs before adapting an operation. Choose a tiny fixture whose expected result is known. State new analytical derivations and their assumptions explicitly.

## Selected definitions

- `stable_baselines3:1` — docs/modules/ppo.md
- `stable_baselines3:2` — stable_baselines3/ppo/ppo.py
- `stable_baselines3:7` — docs/modules/sac.md
- `stable_baselines3:8` — stable_baselines3/sac/sac.py
- `stable_baselines3:18` — docs/guide/vec_envs.md
- `stable_baselines3:20` — stable_baselines3/common/vec_env/vec_normalize.py
- `stable_baselines3:27` — stable_baselines3/common/evaluation.py

Preserve exact component pins and attribution in [the source-use record](source-use.json). Scientific checks in the workflow determine what the resulting computation can establish.
