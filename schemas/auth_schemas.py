token_schema = {
    "type": "object",
    "required": ["refresh", "access"],
    "properties": {
        "refresh": {"type": "string"},
        "access": {"type": "string"}
    },
    "additionalProperties": True
}

registration_schema = {
    "type": "object",
    "required": ["id", "username", "firstName", "lastName", "email", "remoteAddr"],
    "properties": {
        "id": {"type": "integer"},
        "username": {"type": "string"},
        "firstName": {"type": "string"},
        "lastName": {"type": "string"},
        "email": {"type": "string"},
        "remoteAddr": {"type": "string"}
    },
    "additionalProperties": True
}

error_schema = {
    "type": "object",
    "additionalProperties": True
}