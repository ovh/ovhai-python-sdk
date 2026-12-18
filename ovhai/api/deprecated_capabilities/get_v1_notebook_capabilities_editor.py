from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.capability_notebook_editor import CapabilityNotebookEditor
from ...ovhai_types import UNSET, Response, Unset


def _get_kwargs(
    *,
    compatible_with_framework: str | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["compatibleWithFramework"] = compatible_with_framework

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/notebook/capabilities/editor",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> list[CapabilityNotebookEditor] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = CapabilityNotebookEditor.from_dict(
                response_200_item_data
            )

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[list[CapabilityNotebookEditor]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    compatible_with_framework: str | Unset = UNSET,
) -> Response[list[CapabilityNotebookEditor]]:
    """Return list of available editors for notebooks

    Args:
        compatible_with_framework (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[CapabilityNotebookEditor]]
    """

    kwargs = _get_kwargs(
        compatible_with_framework=compatible_with_framework,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    compatible_with_framework: str | Unset = UNSET,
) -> list[CapabilityNotebookEditor] | None:
    """Return list of available editors for notebooks

    Args:
        compatible_with_framework (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[CapabilityNotebookEditor]
    """

    return sync_detailed(
        client=client,
        compatible_with_framework=compatible_with_framework,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    compatible_with_framework: str | Unset = UNSET,
) -> Response[list[CapabilityNotebookEditor]]:
    """Return list of available editors for notebooks

    Args:
        compatible_with_framework (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[CapabilityNotebookEditor]]
    """

    kwargs = _get_kwargs(
        compatible_with_framework=compatible_with_framework,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    compatible_with_framework: str | Unset = UNSET,
) -> list[CapabilityNotebookEditor] | None:
    """Return list of available editors for notebooks

    Args:
        compatible_with_framework (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[CapabilityNotebookEditor]
    """

    return (
        await asyncio_detailed(
            client=client,
            compatible_with_framework=compatible_with_framework,
        )
    ).parsed
