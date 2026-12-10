# Changelog

## Unreleased

Minor: a component entry may list `boundary_condition_defaults`, the boundary conditions that may take the default parameterisation's value (the module's environment: u_ext, u_intraThor, ...; and control offsets whose default means no control acting: Delta_R, R_local_multiplier, ...). An unconnected boundary condition takes the model's parameters file's value, or else the default parameterisation's if listed; with neither it is an error that names it. Existing configs stay valid: without the key, every unconnected boundary condition needs a value in the model's file.

## 0.1.0 — 2026-12-04

The first version: the module config, module array and parameters schemas, moved from
libcuflynx 0.8.1 (`src/libcuflynx/schemas/`). Their rules are unchanged; only each schema's `$id`
and title name this repository.
