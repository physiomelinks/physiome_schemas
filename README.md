# physiome_schemas

JSON Schemas (draft 2020-12) for the files that describe modular physiology models: the
contract between the tools that write and read them. Modules live in many repositories, such as
[physiome-modules](https://github.com/physiomelinks/physiome-modules) and people's own; the
definitions of their files live here, apart from any one tool or library.

| Schema | Files |
|---|---|
| [`schemas/module_config.schema.json`](schemas/module_config.schema.json) | `*_modules_config.json`: a module's components and supermodules, with their ports and variables |
| [`schemas/module_array.schema.json`](schemas/module_array.schema.json) | `<prefix>_module_array.json`: a model's module instances and how they connect |
| [`schemas/parameters.schema.json`](schemas/parameters.schema.json) | `<prefix>_parameters.json` (a model's values) and `parameterisations/<name>/<name>_parameters.json` (a module version's) |
| [`schemas/obs_data.schema.json`](schemas/obs_data.schema.json) | `<name>_obs_data.json`: an experiment's protocol (protocol_info, with protocol_traces and protocol_shapes), the data a calibration is scored against, the outputs to predict and the numbers parameter derivations read |
| [`schemas/params_for_id.schema.json`](schemas/params_for_id.schema.json) | `<prefix>_params_for_id.json`: the parameters a calibration identifies, with their ranges and priors |
| [`schemas/calibration_workflow.schema.json`](schemas/calibration_workflow.schema.json) | `calibration_workflow.json`: ordered calibrations and analyses whose values are merged into one target model |
| [`schemas/derivations.schema.json`](schemas/derivations.schema.json) | `<name>_derivations.json`: parameters calculated from experimental data and other parameters |
| [`schemas/variable_mapping.schema.json`](schemas/variable_mapping.schema.json) | `<prefix>_variable_mapping.csv` (checked in its JSON form): the LaTeX symbol of each model variable |

Used by [libcuflynx](https://github.com/physiomelinks/circulatory_autogen) (circulatory_autogen),
[CUFLynx](https://github.com/physiomelinks/CUFLynx), [PhLynx](https://github.com/physiomelinks/phlynx),
[physiome-modules](https://github.com/physiomelinks/physiome-modules)
and [protocol-kit](https://github.com/physiomelinks/protocol-kit) (obs_data). Some descriptions name
how libcuflynx treats a field (for example which older keys `cuflynx-upgrade` converts).

## Using a version

Each version is a tag, `vMAJOR.MINOR.PATCH`. Pin a tag (or its commit), never `main`, and check
files against the schemas at that tag:

```
git clone --branch v0.2.0 https://github.com/physiomelinks/physiome_schemas
```

A schema's `$id` is `https://github.com/physiomelinks/physiome_schemas/schemas/<name>.schema.json`.

Version numbers say what an update does to files you already have:

- **MAJOR**: a file that passed may now fail (a key removed or renamed, a rule tightened).
- **MINOR**: every file that passed still passes; new optional keys or values are accepted.
- **PATCH**: descriptions, examples and tests only.

## Changing a schema

Every change to a file format is a pull request, reviewed by the maintainers of
circulatory_autogen, PhLynx and CUFLynx before it merges. A PR:

- changes the schema, and adds an example to `examples/valid` (and to `examples/invalid` for a new
  rule) that shows it;
- adds a `CHANGELOG.md` entry under *Unreleased*, saying whether it is a major, minor or patch change.

A release moves *Unreleased* to the new version and tags it. Each tool then pins the new tag in
its own pull request.

## Tests

```
pip install jsonschema pytest
pytest tests
```

`tests/test_schemas.py` checks that every schema is a valid draft 2020-12 schema, that every
file in `examples/valid` passes its schema and every file in `examples/invalid` fails it. An
example's schema follows from its name: `*_modules_config.json`, `*_module_array.json`,
`*_parameters.json`, `*_obs_data.json`, `*_params_for_id.json`, `*_calibration_workflow.json`,
`*_derivations.json` or `*_variable_mapping.json`. The valid examples are files from physiome-modules (the
`heart/vp_wCont_mitral` module config and default parameterisation, and the 3compartment
system model's module array) and from libcuflynx (two obs_data files from
`resources/`, and its params_for_id, calibration workflow, derivations and variable mapping files).

## Licence

Apache-2.0 (`LICENSE`).
