# Changelog

## Unreleased

Minor: two schemas for files libcuflynx writes, moved from libcuflynx 0.8.1 (`src/libcuflynx/schemas/`): `provenance_graph` (`provenance_graph.json`, how each value of a calibration workflow run was set) and `progress` (`progress.json`, the live progress of a Sobol run, an emulator training or a profile likelihood). Their rules are unchanged; only their `$id` and titles name this repository. Examples: a provenance graph and a progress file libcuflynx wrote, and one invalid file each.

## 0.1.0 — 2026-12-04

The first version: the module config, module array and parameters schemas, moved from
libcuflynx 0.8.1 (`src/libcuflynx/schemas/`). Their rules are unchanged; only each schema's `$id`
and title name this repository.
