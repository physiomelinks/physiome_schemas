# Changelog

## Unreleased

Minor: a module array connection may name the port types it couples. An entry of `inp_instances` or `out_instances` may be `{"name": ..., "port_types": [...]}` as well as a plain name; without `port_types` a connection couples every port type the two instances share, as before. Every existing file stays valid.

Minor: the obs_data schema (`<name>_obs_data.json`), moved from libcuflynx 0.8.1 (`src/libcuflynx/schemas/obs_data.schema.json`). Its `$id` and title name this repository. One rule is new: `plot_type` may be a list of plot types, each drawn (a constant against its trace and on a separate_vs_* figure), and its description gives the default for a constant by its unit and protocol (Q-0370). `protocol_info.subexperiment_labels` names each sub-experiment's phase in trace plots (libcuflynx #881). Examples: two of libcuflynx's obs_data files and one with a plot_type list, and four invalid ones (no protocol_info; a series without obs_dt; an empty plot_type list; a sub-experiment label that is not text).

## 0.1.0 — 2026-12-04

The first version: the module config, module array and parameters schemas, moved from
libcuflynx 0.8.1 (`src/libcuflynx/schemas/`). Their rules are unchanged; only each schema's `$id`
and title name this repository.
