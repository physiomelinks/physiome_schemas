# Changelog

## Unreleased

Minor: seven new schemas, for shared files that had none (Q-0286): `user_inputs` (`user_inputs.yaml`, checked as the loaded YAML), `cuflynx_study` (the study manifest), `step_result` and `workflow_result` (a calibration workflow run's results), `emulator_metadata`, `external_models` (C++ coupling) and `simulation` (OpenCOR's `simulation.json` in an OMEX archive, a draft 2020-12 copy of the check in OpenCOR's webapp). Each accepts what its writers write today; the descriptions say which keys are always written, and what the readers check beyond the schema.

## 0.1.0 — 2026-12-04

The first version: the module config, module array and parameters schemas, moved from
libcuflynx 0.8.1 (`src/libcuflynx/schemas/`). Their rules are unchanged; only each schema's `$id`
and title name this repository.
