from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.image_version import ImageVersion
from ...ovhai_types import Response


def _get_kwargs(
    image_id: UUID,
    tag: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/image/{image_id}/version/{tag}".format(
            image_id=quote(str(image_id), safe=""),
            tag=quote(str(tag), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ImageVersion | None:
    if response.status_code == 200:
        response_200 = ImageVersion.from_dict(response.json())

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
) -> Response[Error | ImageVersion]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    image_id: UUID,
    tag: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ImageVersion]:
    """Get partner image version

    Args:
        image_id (UUID):
        tag (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ImageVersion]
    """

    kwargs = _get_kwargs(
        image_id=image_id,
        tag=tag,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    image_id: UUID,
    tag: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | ImageVersion | None:
    """Get partner image version

    Args:
        image_id (UUID):
        tag (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ImageVersion
    """

    return sync_detailed(
        image_id=image_id,
        tag=tag,
        client=client,
    ).parsed


async def asyncio_detailed(
    image_id: UUID,
    tag: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ImageVersion]:
    """Get partner image version

    Args:
        image_id (UUID):
        tag (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ImageVersion]
    """

    kwargs = _get_kwargs(
        image_id=image_id,
        tag=tag,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    image_id: UUID,
    tag: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | ImageVersion | None:
    """Get partner image version

    Args:
        image_id (UUID):
        tag (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ImageVersion
    """

    return (
        await asyncio_detailed(
            image_id=image_id,
            tag=tag,
            client=client,
        )
    ).parsed
