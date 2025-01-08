get_dict = {
    "definitions": {
        "Author": {
            "properties": {
                "author_id": {
                    "type": "integer",
                    "readOnly": "True"
                },
                "first_name": {
                    "type": "string"
                },
                "last_name": {
                    "type": "string"
                },
                "middle_name": {
                    "type": "string"
                }
            }
        }
    },
    "responses": {
        "200": {
            "description": "Shows the authors",
            "schema": {
                "$ref": "#/definitions/Author"
            }
        }
    },
    "tags": ["authors"]
}

post_dict = {
    "parameters": [{
        "in": "body",
        "name": "author params",
        "schema": {
            "$ref": "#/definitions/Author"
        }
    }],
    "responses": {
        "201": {
            "description": "Add the author",
            "schema": {
                "$ref": "#/definitions/Author"
            },
        }
    },
    "tags": ["authors"]
}

get_id_dict = {"definitions": {
    "BookByAuthorSchema": {
        "properties": {
            "id_author": {
                "type": "integer",
                "readOnly": "True"
            },
            "book_id": {
                "type": "integer",
                "readOnly": "True"
            },
            "first_name": {
                "type": "string"
            },
            "last_name": {
                "type": "string"
            },
            "middle_name": {
                "type": "string"
            }
        }
    }
},
    "parameters": [{
        "in": "path",
        "name": "id_author",
        "type": "integer",
        "required": True
    }],
    "responses": {
        "200": {
            "description": "Shows the author by id",
            "schema": {
                "$ref": "#/definitions/BookByAuthorSchema"
            },
        },
        "409": {
            "description": "Key_error: Author with ID like this not found or not have book.",
        }
    },
    "tags": ["authors/<id>"]
}

del_id_dict = {
    "parameters": [{
        "in": "path",
        "name": "id_author",
        "type": "integer",
        "required": True
    }],
"responses": {
        "200": {
            "description": "Author deleted"
        },
        "409": {
            "description": "Key_error: Author with ID like this not found or not have book.",
        }
    },
    "tags": ["authors/<id>"]
}
