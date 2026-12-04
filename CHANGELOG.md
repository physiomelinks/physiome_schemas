# Changelog

## Unreleased

Minor: a module array connection may name the port types it couples. An entry of `inp_instances` or `out_instances` may be `{"name": ..., "port_types": [...]}` as well as a plain name; without `port_types` a connection couples every port type the two instances share, as before. Every existing file stays valid.

## 0.1.0 — 2026-12-04

The first version: the module config, module array and parameters schemas, moved from
libcuflynx 0.8.1 (`src/libcuflynx/schemas/`). Their rules are unchanged; only each schema's `$id`
and title name this repository.
