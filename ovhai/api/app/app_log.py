from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...ovhai_types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    page: int | Unset = UNSET,
    size: int | Unset = UNSET,
    follow: bool | Unset = UNSET,
    replica: str | Unset = UNSET,
    tail: int | Unset = UNSET,
    order: str | Unset = UNSET,
    since: str | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["page"] = page

    params["size"] = size

    params["follow"] = follow

    params["replica"] = replica

    params["tail"] = tail

    params["order"] = order

    params["since"] = since

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/app/{id}/log".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | Error | None:
    if response.status_code == 200:
        response_200 = cast(Any, None)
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

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | Error]:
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
    page: int | Unset = UNSET,
    size: int | Unset = UNSET,
    follow: bool | Unset = UNSET,
    replica: str | Unset = UNSET,
    tail: int | Unset = UNSET,
    order: str | Unset = UNSET,
    since: str | Unset = UNSET,
) -> Response[Any | Error]:
    """Retrieve app logs

    Args:
        id (UUID):
        page (int | Unset):
        size (int | Unset):
        follow (bool | Unset):
        replica (str | Unset):
        tail (int | Unset):
        order (str | Unset):
        since (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        page=page,
        size=size,
        follow=follow,
        replica=replica,
        tail=tail,
        order=order,
        since=since,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
    size: int | Unset = UNSET,
    follow: bool | Unset = UNSET,
    replica: str | Unset = UNSET,
    tail: int | Unset = UNSET,
    order: str | Unset = UNSET,
    since: str | Unset = UNSET,
) -> Any | Error | None:
    """Retrieve app logs

    Args:
        id (UUID):
        page (int | Unset):
        size (int | Unset):
        follow (bool | Unset):
        replica (str | Unset):
        tail (int | Unset):
        order (str | Unset):
        since (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        id=id,
        client=client,
        page=page,
        size=size,
        follow=follow,
        replica=replica,
        tail=tail,
        order=order,
        since=since,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
    size: int | Unset = UNSET,
    follow: bool | Unset = UNSET,
    replica: str | Unset = UNSET,
    tail: int | Unset = UNSET,
    order: str | Unset = UNSET,
    since: str | Unset = UNSET,
) -> Response[Any | Error]:
    """Retrieve app logs

    Args:
        id (UUID):
        page (int | Unset):
        size (int | Unset):
        follow (bool | Unset):
        replica (str | Unset):
        tail (int | Unset):
        order (str | Unset):
        since (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        page=page,
        size=size,
        follow=follow,
        replica=replica,
        tail=tail,
        order=order,
        since=since,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
    size: int | Unset = UNSET,
    follow: bool | Unset = UNSET,
    replica: str | Unset = UNSET,
    tail: int | Unset = UNSET,
    order: str | Unset = UNSET,
    since: str | Unset = UNSET,
) -> Any | Error | None:
    """Retrieve app logs

    Args:
        id (UUID):
        page (int | Unset):
        size (int | Unset):
        follow (bool | Unset):
        replica (str | Unset):
        tail (int | Unset):
        order (str | Unset):
        since (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            page=page,
            size=size,
            follow=follow,
            replica=replica,
            tail=tail,
            order=order,
            since=since,
        )
    ).parsed
