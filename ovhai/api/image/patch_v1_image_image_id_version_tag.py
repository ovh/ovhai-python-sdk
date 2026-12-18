from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.update_image_version import UpdateImageVersion
from ...ovhai_types import Response


def _get_kwargs(
    image_id: str,
    tag: str,
    *,
    body: UpdateImageVersion,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/image/{image_id}/version/{tag}".format(
            image_id=quote(str(image_id), safe=""),
            tag=quote(str(tag), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | Error | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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
) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    image_id: str,
    tag: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateImageVersion,
) -> Response[Any | Error]:
    """Update a partner image version (pushing requires the version to be already mirrored)

    Args:
        image_id (str):
        tag (str):
        body (UpdateImageVersion):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        image_id=image_id,
        tag=tag,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    image_id: str,
    tag: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateImageVersion,
) -> Any | Error | None:
    """Update a partner image version (pushing requires the version to be already mirrored)

    Args:
        image_id (str):
        tag (str):
        body (UpdateImageVersion):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        image_id=image_id,
        tag=tag,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    image_id: str,
    tag: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateImageVersion,
) -> Response[Any | Error]:
    """Update a partner image version (pushing requires the version to be already mirrored)

    Args:
        image_id (str):
        tag (str):
        body (UpdateImageVersion):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        image_id=image_id,
        tag=tag,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    image_id: str,
    tag: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateImageVersion,
) -> Any | Error | None:
    """Update a partner image version (pushing requires the version to be already mirrored)

    Args:
        image_id (str):
        tag (str):
        body (UpdateImageVersion):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            image_id=image_id,
            tag=tag,
            client=client,
            body=body,
        )
    ).parsed
