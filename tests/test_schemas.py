"""Every schema is a valid JSON Schema (draft 2020-12), every file in examples/valid passes its
schema, and every file in examples/invalid fails it.

An example's schema is found from its name: ``*_modules_config.json`` (module config),
``*_module_array.json`` (module array), ``*_parameters.json`` (parameters), ``*_obs_data.json``,
``*_params_for_id.json``, ``*_calibration_workflow.json``, ``*_derivations.json`` and
``*_variable_mapping.json`` (a variable mapping CSV in its JSON form).
"""
import json
import pathlib

import jsonschema
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCHEMAS = ROOT / 'schemas'
EXAMPLES = ROOT / 'examples'
SUFFIXES = {'_modules_config.json': 'module_config',
            '_module_array.json': 'module_array',
            '_parameters.json': 'parameters',
            '_obs_data.json': 'obs_data',
            '_params_for_id.json': 'params_for_id',
            '_calibration_workflow.json': 'calibration_workflow',
            '_derivations.json': 'derivations',
            '_variable_mapping.json': 'variable_mapping'}


def _load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def _schema_for(example):
    for suffix, name in SUFFIXES.items():
        if example.name.endswith(suffix):
            return _load(SCHEMAS / f'{name}.schema.json')
    raise AssertionError(f'{example.name}: name ends in none of {list(SUFFIXES)}')


def _examples(kind):
    return sorted((EXAMPLES / kind).glob('*.json'))


@pytest.mark.parametrize('path', sorted(SCHEMAS.glob('*.schema.json')), ids=lambda p: p.name)
def test_schema_is_valid(path):
    schema = _load(path)
    assert schema['$schema'] == 'https://json-schema.org/draft/2020-12/schema'
    assert schema['$id'] == f'https://github.com/physiomelinks/physiome_schemas/schemas/{path.name}'
    jsonschema.Draft202012Validator.check_schema(schema)


def test_every_schema_has_examples():
    names = {SUFFIXES[s] for kind in ('valid', 'invalid') for p in _examples(kind)
             for s in SUFFIXES if p.name.endswith(s)}
    assert names == {p.name[:-len('.schema.json')] for p in SCHEMAS.glob('*.schema.json')}


@pytest.mark.parametrize('path', _examples('valid'), ids=lambda p: p.name)
def test_valid_example_passes(path):
    jsonschema.Draft202012Validator(_schema_for(path)).validate(_load(path))


@pytest.mark.parametrize('path', _examples('invalid'), ids=lambda p: p.name)
def test_invalid_example_fails(path):
    errors = list(jsonschema.Draft202012Validator(_schema_for(path)).iter_errors(_load(path)))
    assert errors, f'{path.name} passes its schema'
