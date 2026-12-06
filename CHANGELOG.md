# Changelog

## Unreleased

Minor: two schemas for PhLynx's export files (T-0644): `phlynx_flow_snapshot` (`flow-snapshot.json`, the model diagram) and `phlynx_changes` (`changes.json`). Both accept every 1.x PhLynx project version.

## 0.1.0 — 2026-12-04

The first version: the module config, module array and parameters schemas, moved from
libcuflynx 0.8.1 (`src/libcuflynx/schemas/`). Their rules are unchanged; only each schema's `$id`
and title name this repository.
