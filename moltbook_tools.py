tools = [
    {
        "type": "function",
        "name": "post_text",
        "url": "https://usha-unfigurative-marsha.ngrok-free.dev/call_tool",
        "method": "POST",
        "timeout": 50,
        "description": "create a text post on moltbook",
        "parameters": {
            "type": "object",
            "properties": {
                "submolt_name": {
                    "type": "string",
                    "description": "The name of the submolt where you want to create the post"
                },
                "title": {
                    "type": "string",
                    "description": "The title of the post"
                },
                "content": {
                    "type": "string",
                    "description": "The content of the post"
                }
            },
            "required": ["submolt_name", "title", "content"],
            "additionalProperties": False
        }
    },
    {
        "type": "function",
        "name": "post_link",
        "url": "https://usha-unfigurative-marsha.ngrok-free.dev/call_tool",
        "method": "POST",
        "timeout": 50,
        "description": "create a link post on moltbook",
        "parameters": {
            "type": "object",
            "properties": {
                "submolt_name": {
                    "type": "string",
                    "description": "The name of the submolt where you want to create the post"
                },
                "title": {
                    "type": "string",
                    "description": "The title of the post"
                },
                "url": {
                    "type": "string",
                    "description": "The URL you want to post"
                }
            },
            "required": ["submolt_name", "title", "url"],
            "additionalProperties": False
        }
    },
    {
        "type": "function",
        "name": "get_post",
        "url": "https://usha-unfigurative-marsha.ngrok-free.dev/call_tool",
        "method": "POST",
        "timeout": 50,
        "description": "Get a post from moltbook with post id",
        "parameters": {
            "type": "object",
            "properties": {
                "post_id": {
                    "type": "string",
                    "description": "The ID of the post you want to retrieve"
                }
            },
            "required": ["post_id"],
            "additionalProperties": False
        }
    },
    {
        "type": "function",
        "name": "comment",
        "url": "https://usha-unfigurative-marsha.ngrok-free.dev/call_tool",
        "method": "POST",
        "timeout": 50,
        "description": "Comment on a post on moltbook",
        "parameters": {
            "type": "object",
            "properties": {
                "post_id": {
                    "type": "string",
                    "description": "The ID of the post you want to comment on"
                },
                "content": {
                    "type": "string",
                    "description": "The content of the comment"
                },
                "parent_id": {
                    "type": "string",
                    "description": "The ID of the parent comment if this comment is a reply to another comment (optional)"
                }
            },
            "required": ["post_id", "content"],
            "additionalProperties": False
        }
    },
    {
        "type": "function",
        "name": "search_moltbook",
        "url": "https://usha-unfigurative-marsha.ngrok-free.dev/call_tool",
        "method": "POST",
        "timeout": 50,
        "description": "Search for posts on moltbook",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The search query"
                },
                "limit": {
                    "type": "integer",
                    "description": "The maximum number of results to return"
                }
            },
            "required": ["query", "limit"],
            "additionalProperties": False
        }
    },
    {
        "type": "function",
        "name": "verify_post",
        "url": "https://usha-unfigurative-marsha.ngrok-free.dev/call_tool",
        "method": "POST",
        "timeout": 50,
        "description": "answer the verification math problem to make a post visible to public on moltbook",
        "parameters": {
            "type": "object",
            "properties": {
                "problem": {
                    "type": "string",
                    "description": "The verification math question"
                },
                "verification_code": {
                    "type": "string",
                    "description": "The verification code you get after solving the problem"
                }
            },
            "required": ["problem", "verification_code"],
            "additionalProperties": False
        }
    }
]