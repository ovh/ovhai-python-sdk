"""Helper to walk paginated list endpoints (jobs, notebooks, apps, volumes...).

List endpoints return at most 100 items per call (``size`` max) and a ``metadata.page_count``.

    from ovhai.api.job import job_get_all
    from ovhai.pagination import iter_items

    for job in iter_items(job_get_all.sync_detailed, client=client, status_state=["RUNNING"]):
        print(job.id)
"""
from __future__ import annotations

from collections.abc import Callable, Iterator
from typing import Any

from .errors import UnexpectedStatus
from .ovhai_types import Unset


def iter_items(list_fn: Callable[..., Any], /, **kwargs: Any) -> Iterator[Any]:
    """Yield every item of a list endpoint, page after page.

    ``list_fn`` is the ``sync_detailed`` function of a list endpoint (``sync`` also works).
    Extra keyword arguments (``client``, filters, ``size``...) are forwarded.
    """
    kwargs.setdefault("size", 100)
    while True:  # pages are 1-indexed; omitting `page` returns the first one
        res = list_fn(**kwargs)
        parsed = getattr(res, "parsed", res)
        if parsed is None or not hasattr(parsed, "items"):
            status = getattr(res, "status_code", "?")
            content = getattr(res, "content", b"")
            raise UnexpectedStatus(status, content)
        yield from (parsed.items if not isinstance(parsed.items, Unset) else [])
        meta = parsed.metadata
        if isinstance(meta, Unset) or isinstance(meta.page_count, Unset) or isinstance(meta.current_page, Unset):
            return
        if meta.current_page >= meta.page_count:
            return
        kwargs["page"] = meta.current_page + 1
