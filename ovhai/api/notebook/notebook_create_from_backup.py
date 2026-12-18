from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.notebook import Notebook
from ...models.notebook_fork_info import NotebookForkInfo
from ...ovhai_types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    backup_id: UUID,
    *,
    body: NotebookForkInfo | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/notebook/{id}/backup/{backup_id}/fork".format(
            id=quote(str(id), safe=""),
            backup_id=quote(str(backup_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | Notebook | None:
    if response.status_code == 200:
        response_200 = Notebook.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = Error.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | Notebook]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    backup_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: NotebookForkInfo | Unset = UNSET,
) -> Response[Error | Notebook]:
    """Create notebook from existing backup

    Args:
        id (UUID):
        backup_id (UUID):
        body (NotebookForkInfo | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Notebook]
    """

    kwargs = _get_kwargs(
        id=id,
        backup_id=backup_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    backup_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: NotebookForkInfo | Unset = UNSET,
) -> Error | Notebook | None:
    """Create notebook from existing backup

    Args:
        id (UUID):
        backup_id (UUID):
        body (NotebookForkInfo | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Notebook
    """

    return sync_detailed(
        id=id,
        backup_id=backup_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    backup_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: NotebookForkInfo | Unset = UNSET,
) -> Response[Error | Notebook]:
    """Create notebook from existing backup

    Args:
        id (UUID):
        backup_id (UUID):
        body (NotebookForkInfo | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Notebook]
    """

    kwargs = _get_kwargs(
        id=id,
        backup_id=backup_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    backup_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: NotebookForkInfo | Unset = UNSET,
) -> Error | Notebook | None:
    """Create notebook from existing backup

    Args:
        id (UUID):
        backup_id (UUID):
        body (NotebookForkInfo | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Notebook
    """

    return (
        await asyncio_detailed(
            id=id,
            backup_id=backup_id,
            client=client,
            body=body,
        )
    ).parsed
