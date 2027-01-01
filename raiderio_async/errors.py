from aiohttp import ClientError


class RaiderIOError(ClientError):
    """
    Raider.IO sent a response that can't be used.

    The message never contains the request URL, because that can include the API key.
    """

    def __init__(self, message: str, status: int):
        super().__init__(message)
        self.status = status


class RequestBlocked(RaiderIOError):
    """Cloudflare blocked the request before it reached Raider.IO."""

    def __init__(self, resource: str, status: int):
        super().__init__(f"Cloudflare blocked the request to {resource} (HTTP {status})", status)


class RateLimited(RaiderIOError):
    """
    Raider.IO's rate limit was exceeded.

    `retry_after` is the number of seconds to wait, or None if Raider.IO didn't say.
    """

    def __init__(self, resource: str, status: int, retry_after: int | None = None):
        wait = f", retry after {retry_after} seconds" if retry_after is not None else ""
        super().__init__(f"Rate limited on {resource} (HTTP {status}){wait}", status)
        self.retry_after = retry_after
