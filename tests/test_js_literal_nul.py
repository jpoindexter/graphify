import pytest
from graphify.extract import extract_js


@pytest.mark.parametrize('suffix', ['.js', '.mjs', '.ts', '.tsx'])
@pytest.mark.parametrize('literal', ['"before\x00after"', '`before\x00after`', '/before\x00after/'])
def test_literal_nul_does_not_hide_functions(tmp_path, suffix, literal):
    path = tmp_path / ('binary' + suffix)
    source = f'export function before() {{ return {literal}; }}\nexport function after() {{ return before(); }}\n'
    path.write_bytes(source.encode())
    result = extract_js(path)
    assert not result.get('parse_errors')
    assert {'before()', 'after()'} <= {n['label'] for n in result['nodes']}
    assert any(e['relation'] == 'calls' and e['source_location'] == 'L2' for e in result['edges'])
    assert path.read_bytes() == source.encode()


@pytest.mark.parametrize('source', ['const value = \x00;\n', 'const value = `${\x00}`;\n', 'const value = "\x00";\nfunction broken( {\n'])
def test_invalid_code_is_not_repaired(tmp_path, source):
    path = tmp_path / 'invalid.js'
    path.write_bytes(source.encode())
    assert extract_js(path).get('parse_errors')
