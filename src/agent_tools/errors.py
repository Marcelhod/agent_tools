"""Error type surfaced to MCP clients."""


class ScaffoldError(Exception):
    """Raised when a scaffolding step cannot complete.

    Raising (rather than returning a string) makes the MCP SDK mark the tool
    result as an error, so the calling agent can react instead of treating a
    failure message as a successful result.
    """
