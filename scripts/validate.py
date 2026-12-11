"""Check skill packaging, routing coverage, and calculator smoke tests."""

import importlib.util
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / '.agents' / 'skills'
ORCHESTRATOR = 'sa-orchestrator'
REQUIRED_SECTIONS = ('Inputs', 'Workflow', 'Deliverables', 'Quality gate', 'Example invocation')


def require(condition, message):
    if not condition:
        raise SystemExit(f'FAIL: {message}')


def validate_skills():
    index = json.loads((ROOT / 'skill-index.json').read_text(encoding='utf-8'))
    names = {skill['name'] for skill in index}
    require(len(names) == len(index), 'duplicate skill names in the index')
    require(ORCHESTRATOR in names, 'the orchestrator is missing from the index')
    require({folder.name for folder in SKILLS.iterdir() if folder.is_dir()} == names,
            'skill directories differ from the index')

    for skill in index:
        name = skill['name']
        require(re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name), f'invalid skill name: {name}')
        require(skill['priority'] in {'P0', 'P1', 'P2'}, f'invalid installation priority: {name}')
        manifest = (SKILLS / name / 'SKILL.md').read_text(encoding='utf-8')
        front_matter = re.fullmatch(r'---\n(.+?)\n---\n(.*)', manifest, re.DOTALL)
        require(front_matter, f'missing front matter: {name}')
        metadata, body = front_matter.groups()
        lines = metadata.splitlines()
        require(lines[0] == f'name: {name}', f'front matter name differs from the index: {name}')
        require(len(lines) > 1 and lines[1].startswith('description: '), f'missing description: {name}')
        description = json.loads(lines[1].removeprefix('description: '))
        require(description == skill['description'] and 0 < len(description) <= 1024,
                f'invalid description or index mismatch: {name}')
        headings = set(re.findall(r'^## (.+)$', body, re.MULTILINE))
        require(set(REQUIRED_SECTIONS) <= headings, f'missing required section: {name}')

    orchestrator = SKILLS / ORCHESTRATOR
    routing = (orchestrator / 'references' / 'routing.md').read_text(encoding='utf-8')
    roles = set(re.findall(r'^\| `([a-z0-9-]+)` \|', routing, re.MULTILINE))
    require(roles == names - {ORCHESTRATOR}, 'orchestrator role mapping differs from the specialist index')
    for path in ('references/operations.md', 'references/quick-start.md', 'references/manual-evals.md'):
        require((orchestrator / path).is_file(), f'missing orchestrator reference: {path}')
    manual_cases = (ROOT / 'evals' / 'manual-cases.md').read_text(encoding='utf-8')
    cases = set(re.findall(r'^## ([a-z0-9-]+)$', manual_cases, re.MULTILINE))
    require(cases == names - {ORCHESTRATOR}, 'manual evaluation cases differ from the specialist index')

    for path in (ROOT / 'templates' / 'opportunity-context.json',
                 orchestrator / 'assets' / 'run-state.example.json'):
        require(isinstance(json.loads(path.read_text(encoding='utf-8')), dict), f'invalid JSON object: {path.name}')
    discovery = SKILLS / 'aws-solution-discovery'
    interface = (discovery / 'agents' / 'openai.yaml').read_text(encoding='utf-8')
    for icon in re.findall(r'^  icon_(?:small|large): (.+)$', interface, re.MULTILINE):
        require((discovery / icon).is_file(), f'missing AWS discovery icon: {icon}')
    return len(names)


def load_calculator(skill, filename):
    path = SKILLS / skill / 'scripts' / filename
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def check_calculators():
    costs = load_calculator('aws-cost-estimation', 'usage_cost.py')
    result = costs.calculate({'currency': 'USD', 'items': [
        {'name': 'test', 'environment': 'Dev', 'quantity': 2000, 'price_per_unit': 2,
         'billing_unit_size': 1000, 'unit': 'requests', 'source': 'synthetic'},
    ]})
    require(result['total'] == '4', 'AWS usage cost smoke test')

    inference = load_calculator('llm-inference-sizing', 'inference_memory.py')
    memory = inference.estimate(2**30, 8, 2, 1, 1, 8, 1024, 1)
    require(memory['weight_gib'] == 1 and memory['kv_gib'] == 4096 / 2**30,
            'LLM inference memory smoke test')


if __name__ == '__main__':
    count = validate_skills()
    check_calculators()
    print(f'PASS: {count} skill manifests, routing coverage, templates, and two arithmetic smoke tests.')
