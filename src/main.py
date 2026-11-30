import json

def validate_transition(transitions, graph):
    """Validate if transitions match the UX navigation graph."""
    current_state = 'start'
    for transition in transitions:
        if transition not in graph[current_state]:
            return False
        current_state = graph[current_state][transition]
    return current_state == 'end'

def extract_transitions(log):
    """Extract screen transitions from the log."""
    return [entry['screen'] for entry in log]

def build_navigation_graph(log):
    """Build a navigation graph from the log."""
    graph = {'start': {}}
    current_state = 'start'
    for entry in log:
        if entry['screen'] not in graph[current_state]:
            graph[current_state][entry['screen']] = entry['next_screen']
            if entry['next_screen'] not in graph:
                graph[entry['next_screen']] = {}
        current_state = entry['next_screen']
    graph['end'] = {}
    return graph

def demo() -> dict:
    """Run the validator on small sample data."""
    log = [
        {'timestamp': 1, 'screen': 'home', 'next_screen': 'menu'},
        {'timestamp': 2, 'screen': 'menu', 'next_screen': 'settings'},
        {'timestamp': 3, 'screen': 'settings', 'next_screen': 'end'}
    ]
    transitions = extract_transitions(log)
    graph = build_navigation_graph(log)
    is_valid = validate_transition(transitions, graph)
    return {'log': log, 'transitions': transitions, 'graph': graph, 'is_valid': is_valid}

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
