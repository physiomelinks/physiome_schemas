# Changelog

## Unreleased

Minor: a calibration workflow's `module_library_dirs` entry may be a library release, `{url, sha256[, tag]}` (an archive libcuflynx downloads and checks), as well as a folder. Examples: a valid workflow listing a release, and an invalid one whose release has no sha256.

Minor: four schemas moved from libcuflynx 0.8.1 (`src/libcuflynx/schemas/`): `params_for_id` (`<prefix>_params_for_id.json`), `calibration_workflow` (`calibration_workflow.json`), `derivations` (`<name>_derivations.json`) and `variable_mapping` (`<prefix>_variable_mapping.csv`, checked in its JSON form). Their rules are unchanged; only their `$id` and titles name this repository. Examples: libcuflynx's own files, physiome-modules' `LVprop_derivations.json` (a module library parameterisation's derivations), and one invalid file each (for params_for_id, an entry with the CSV form's columns `vessel_name`, `param_name` and `param_type`).

`derivations` also takes CA #813's change: a `python` derivation may list `fixed_constants`, each an object with a `value` and `units` (a `cellml` one may not give them), and its constants are parameters a generated model evaluates the function with. Examples: `python_constants_derivations.json` (valid), `python_constant_without_units_derivations.json` (invalid).

## 0.2.0 — 2026-12-17

Minor: a module array connection may name the port types it couples. An entry of `inp_instances` or `out_instances` may be `{"name": ..., "port_types": [...]}` as well as a plain name; without `port_types` a connection couples every port type the two instances share, as before. Every existing file stays valid.

Minor: obs_data's chained-emulator keys, from libcuflynx (physiomelinks/circulatory_autogen#744, by Rashmini). protocol_info gains `subexperiment_types` (a type label per sub-experiment), `emulator_ranges` (per type: the sim_times, pre_times, inputs and params_to_change ranges emulator training samples, a params_to_change range being a {min, max} or a shape range over a protocol_shapes entry's fields) and `emulator_types` (per type: `start_states`, and `end_states` "emulated" or "start"). Examples: one valid chained-emulator protocol, and two invalid ones (a range without max; an unknown end_states).

Minor: an obs_data input item may be a series (`data_type: series`, a `value` list with `obs_dt`, or `t_path` and `value_path`), which a python derivation reads (libcuflynx #824; one valid and one invalid example).

The plot types `pooled` and `pooled_vs_exp_name` (a constant on one figure with every constant of its label, against the params_to_change value that varies across them or against its experiment's label) replace `separate_vs_subexp` and `separate_vs_params_to_change`, which no release had, and the constant default is `horizontal`, plus `pooled` when another constant shares its label (`pooled` only in another unit). New data_item key `plot_vs` (string or null): the params_to_change key a pooled figure is drawn against (Q-0383). Examples: the plot_type list example uses `pooled` and `plot_vs`; an invalid one has a numeric `plot_vs`.

Minor: the obs_data schema (`<name>_obs_data.json`), moved from libcuflynx 0.8.1 (`src/libcuflynx/schemas/obs_data.schema.json`). Its `$id` and title name this repository. One rule is new: `plot_type` may be a list of plot types, each drawn (a constant against its trace and on a pooled figure), and its description gives the default for a constant by its unit and protocol (Q-0370). `protocol_info.subexperiment_labels` names each sub-experiment's phase in trace plots (libcuflynx #881). Examples: two of libcuflynx's obs_data files and one with a plot_type list, and four invalid ones (no protocol_info; a series without obs_dt; an empty plot_type list; a sub-experiment label that is not text).

## 0.1.0 — 2026-12-04

The first version: the module config, module array and parameters schemas, moved from
libcuflynx 0.8.1 (`src/libcuflynx/schemas/`). Their rules are unchanged; only each schema's `$id`
and title name this repository.
