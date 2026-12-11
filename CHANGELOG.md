# Changelog

## Unreleased

Minor: four schemas moved from libcuflynx 0.8.1 (`src/libcuflynx/schemas/`): `params_for_id` (`<prefix>_params_for_id.json`), `calibration_workflow` (`calibration_workflow.json`), `derivations` (`<name>_derivations.json`) and `variable_mapping` (`<prefix>_variable_mapping.csv`, checked in its JSON form). Their rules are unchanged; only their `$id` and titles name this repository. Examples: libcuflynx's own files, physiome-modules' `LVprop_derivations.json` (a module library parameterisation's derivations), and one invalid file each (for params_for_id, an entry with the CSV form's columns `vessel_name`, `param_name` and `param_type`).

`derivations` also takes CA #813's change: a `python` derivation may list `fixed_constants`, each an object with a `value` and `units` (a `cellml` one may not give them), and its constants are parameters a generated model evaluates the function with. Examples: `python_constants_derivations.json` (valid), `python_constant_without_units_derivations.json` (invalid).

## 0.1.0 — 2026-12-04

The first version: the module config, module array and parameters schemas, moved from
libcuflynx 0.8.1 (`src/libcuflynx/schemas/`). Their rules are unchanged; only each schema's `$id`
and title name this repository.
