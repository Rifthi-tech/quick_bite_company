# Simple in-memory event bus: a dictionary of event name -> list of listeners.
_listeners = {}

def subscribe(event_name, listener):
    _listeners.setdefault(event_name, []).append(listener)

def publish(event_name, data):
    for listener in _listeners.get(event_name, []):
        try:
            listener(data)
        except Exception as error:
            # One failing listener must not stop the others or the order.
            print(f"WARNING: {listener.__module__}.{listener.__name__} failed: {error}")