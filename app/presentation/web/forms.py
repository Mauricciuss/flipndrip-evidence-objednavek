from urllib.parse import parse_qs

from fastapi import Request


async def read_form_values(request: Request) -> dict[str, str]:
    """Read simple URL-encoded forms."""
    parsed = parse_qs((await request.body()).decode())
    return {key: values[0] for key, values in parsed.items() if values}
