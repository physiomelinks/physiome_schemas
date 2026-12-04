# Changelog

## Unreleased

Patch: the module config's `boundary_condition` kind and the parameters schema say where a boundary condition's value comes from. A default for it in the module's default parameterisation is recommended but optional; unconnected and with no value anywhere, the user is asked for one. No rule changes.

## 0.1.0 — 2026-12-04

The first version: the module config, module array and parameters schemas, moved from
libcuflynx 0.8.1 (`src/libcuflynx/schemas/`). Their rules are unchanged; only each schema's `$id`
and title name this repository.
