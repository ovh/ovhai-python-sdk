from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.notebook_backup_list import NotebookBackupList
from ...models.order import Order
from ...ovhai_types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    page: int | None | Unset = UNSET,
    size: int | None | Unset = UNSET,
    order: Order | Unset = UNSET,
    sort: None | str | Unset = UNSET,
    updated_after: int | None | Unset = UNSET,
    updated_before: int | None | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_page: int | None | Unset
    if isinstance(page, Unset):
        json_page = UNSET
    else:
        json_page = page
    params["page"] = json_page

    json_size: int | None | Unset
    if isinstance(size, Unset):
        json_size = UNSET
    else:
        json_size = size
    params["size"] = json_size

    json_order: str | Unset = UNSET
    if not isinstance(order, Unset):
        json_order = order.value if order else None

    params["order"] = json_order

    json_sort: None | str | Unset
    if isinstance(sort, Unset):
        json_sort = UNSET
    else:
        json_sort = sort
    params["sort"] = json_sort

    json_updated_after: int | None | Unset
    if isinstance(updated_after, Unset):
        json_updated_after = UNSET
    else:
        json_updated_after = updated_after
    params["updatedAfter"] = json_updated_after

    json_updated_before: int | None | Unset
    if isinstance(updated_before, Unset):
        json_updated_before = UNSET
    else:
        json_updated_before = updated_before
    params["updatedBefore"] = json_updated_before

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/notebook/{id}/backup".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | NotebookBackupList | None:
    if response.status_code == 200:
        response_200 = NotebookBackupList.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | NotebookBackupList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | None | Unset = UNSET,
    size: int | None | Unset = UNSET,
    order: Order | Unset = UNSET,
    sort: None | str | Unset = UNSET,
    updated_after: int | None | Unset = UNSET,
    updated_before: int | None | Unset = UNSET,
) -> Response[Error | NotebookBackupList]:
    """List all backups related to this notebook

    Args:
        id (UUID):
        page (int | None | Unset): page index in the result set
        size (int | None | Unset): page size
        order (Order | Unset):
        sort (None | str | Unset): sort the result set with field Example: status.state.
        updated_after (int | None | Unset): unix timestamp to filter results updated after
        updated_before (int | None | Unset): unix timestamp to filter results updated before

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | NotebookBackupList]
    """

    kwargs = _get_kwargs(
        id=id,
        page=page,
        size=size,
        order=order,
        sort=sort,
        updated_after=updated_after,
        updated_before=updated_before,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | None | Unset = UNSET,
    size: int | None | Unset = UNSET,
    order: Order | Unset = UNSET,
    sort: None | str | Unset = UNSET,
    updated_after: int | None | Unset = UNSET,
    updated_before: int | None | Unset = UNSET,
) -> Error | NotebookBackupList | None:
    """List all backups related to this notebook

    Args:
        id (UUID):
        page (int | None | Unset): page index in the result set
        size (int | None | Unset): page size
        order (Order | Unset):
        sort (None | str | Unset): sort the result set with field Example: status.state.
        updated_after (int | None | Unset): unix timestamp to filter results updated after
        updated_before (int | None | Unset): unix timestamp to filter results updated before

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | NotebookBackupList
    """

    return sync_detailed(
        id=id,
        client=client,
        page=page,
        size=size,
        order=order,
        sort=sort,
        updated_after=updated_after,
        updated_before=updated_before,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | None | Unset = UNSET,
    size: int | None | Unset = UNSET,
    order: Order | Unset = UNSET,
    sort: None | str | Unset = UNSET,
    updated_after: int | None | Unset = UNSET,
    updated_before: int | None | Unset = UNSET,
) -> Response[Error | NotebookBackupList]:
    """List all backups related to this notebook

    Args:
        id (UUID):
        page (int | None | Unset): page index in the result set
        size (int | None | Unset): page size
        order (Order | Unset):
        sort (None | str | Unset): sort the result set with field Example: status.state.
        updated_after (int | None | Unset): unix timestamp to filter results updated after
        updated_before (int | None | Unset): unix timestamp to filter results updated before

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | NotebookBackupList]
    """

    kwargs = _get_kwargs(
        id=id,
        page=page,
        size=size,
        order=order,
        sort=sort,
        updated_after=updated_after,
        updated_before=updated_before,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | None | Unset = UNSET,
    size: int | None | Unset = UNSET,
    order: Order | Unset = UNSET,
    sort: None | str | Unset = UNSET,
    updated_after: int | None | Unset = UNSET,
    updated_before: int | None | Unset = UNSET,
) -> Error | NotebookBackupList | None:
    """List all backups related to this notebook

    Args:
        id (UUID):
        page (int | None | Unset): page index in the result set
        size (int | None | Unset): page size
        order (Order | Unset):
        sort (None | str | Unset): sort the result set with field Example: status.state.
        updated_after (int | None | Unset): unix timestamp to filter results updated after
        updated_before (int | None | Unset): unix timestamp to filter results updated before

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | NotebookBackupList
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            page=page,
            size=size,
            order=order,
            sort=sort,
            updated_after=updated_after,
            updated_before=updated_before,
        )
    ).parsed
