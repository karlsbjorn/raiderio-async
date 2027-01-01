# raiderio-async

A simple async library for the [Raider.IO](https://raider.io/) API made primarily for a Discord bot.

# Example

```python
from raiderio_async import RaiderIO

async with RaiderIO() as rio:
    affixes = await rio.get_mythic_plus_affixes("eu")
```

# Errors

All errors are subclasses of `RaiderIOError`, which is an `aiohttp.ClientError`.

- `RequestBlocked`: Cloudflare blocked the request.
- `RateLimited`: too many requests. `retry_after` is the number of seconds to wait, or `None`.

Errors that Raider.IO reports as JSON, such as an unknown guild, are returned as a dictionary with an `error` key.
