
session_store = {}


def get_session_history(session_id: str):
    if session_id not in session_store:
        session_store[session_id] = []

    return session_store[session_id]
