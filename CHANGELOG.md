# Changelog

## Unreleased

Minor: a calibration workflow's `module_library_dirs` entry may be a library release, `{url, sha256[, tag]}` (an archive libcuflynx downloads and checks), as well as a folder. Examples: a valid workflow listing a release, and an invalid one whose release has no sha256.

Minor: four schemas moved from libcuflynx 0.8.1 (`src/libcuflynx/schemas/`): `params_for_id` (`<prefix>_params_for_id.json`), `calibration_workflow` (`calibration_workflow.json`), `derivations` (`<name>_derivations.json`) and `variable_mapping` (`<prefix>_variable_mapping.csv`, checked in its JSON form). Their rules are unchanged; only their `$id` and titles name this repository. Examples: libcuflynx's own files, and one invalid file each (for params_for_id, an entry with the CSV form's columns `vessel_name`, `param_name` and `param_type`).

## 0.1.0 — 2026-12-04

The first version: the module config, module array and parameters schemas, moved from
libcuflynx 0.8.1 (`src/libcuflynx/schemas/`). Their rules are unchanged; only each schema's `$id`
and title name this repository.
