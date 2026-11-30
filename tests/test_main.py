from src.main import validate_transition, extract_transitions, build_navigation_graph, demo

def test_validate_transition():
    graph = {
        'start': {'home': 'menu'},
        'menu': {'menu': 'settings'},
        'settings': {'settings': 'end'},
        'end': {}
    }
    transitions = ['home', 'menu', 'settings']
    assert validate_transition(transitions, graph) is True

def test_extract_transitions():
    log = [
        {'timestamp': 1, 'screen': 'home', 'next_screen': 'menu'},
        {'timestamp': 2, 'screen': 'menu', 'next_screen': 'settings'},
        {'timestamp': 3, 'screen': 'settings', 'next_screen': 'end'}
    ]
    assert extract_transitions(log) == ['home', 'menu', 'settings']

def test_build_navigation_graph():
    log = [
        {'timestamp': 1, 'screen': 'home', 'next_screen': 'menu'},
        {'timestamp': 2, 'screen': 'menu', 'next_screen': 'settings'},
        {'timestamp': 3, 'screen': 'settings', 'next_screen': 'end'}
    ]
    graph = build_navigation_graph(log)
    assert graph == {
        'end': {},
        'menu': {'menu': 'settings'},
        'settings': {'settings': 'end'},
        'start': {'home': 'menu'}
    }

def test_demo():
    result = demo()
    assert result == {
        'graph': {
            'end': {},
            'menu': {'menu': 'settings'},
            'settings': {'settings': 'end'},
            'start': {'home': 'menu'}
        },
        'is_valid': True,
        'log': [
            {'next_screen': 'menu', 'screen': 'home', 'timestamp': 1},
            {'next_screen': 'settings', 'screen': 'menu', 'timestamp': 2},
            {'next_screen': 'end', 'screen': 'settings', 'timestamp': 3}
        ],
        'transitions': ['home', 'menu', 'settings']
    }
