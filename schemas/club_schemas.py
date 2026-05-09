club_schema = {
    "type": "object",
    "required": [
        "id",
        "bookTitle",
        "bookAuthors",
        "publicationYear",
        "description",
        "telegramChatLink"
    ],
    "properties": {
        "id": {"type": "integer"},
        "name": {"type": "string"},
        "bookTitle": {"type": "string"},
        "bookAuthors": {"type": "string"},
        "publicationYear": {"type": "integer"},
        "description": {"type": "string"},
        "telegramChatLink": {"type": "string"},
        "owner": {"type": ["integer", "null"]},
        "members": {"type": "array"},
        "reviews": {"type": "array"},
        "created": {"type": "string"},
        "modified": {"type": ["string", "null"]}
    }
}

club_list_schema = {
    "type": "object",
    "required": ["count", "next", "previous", "results"],
    "properties": {
        "count": {"type": "integer"},
        "next": {"type": ["string", "null"]},
        "previous": {"type": ["string", "null"]},
        "results": {
            "type": "array",
            "items": club_schema
        }
    }
}