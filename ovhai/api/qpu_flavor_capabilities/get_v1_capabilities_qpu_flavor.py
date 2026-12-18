from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.capability_qpu_flavor_list import CapabilityQPUFlavorList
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
        "url": "/v1/capabilities/qpu-flavor",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CapabilityQPUFlavorList | None:
    if response.status_code == 200:
        response_200 = CapabilityQPUFlavorList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CapabilityQPUFlavorList]:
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
) -> Response[CapabilityQPUFlavorList]:
    """Return available QPU flavors in the current region

    Args:
        compatible_with_framework (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CapabilityQPUFlavorList]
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
) -> CapabilityQPUFlavorList | None:
    """Return available QPU flavors in the current region

    Args:
        compatible_with_framework (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CapabilityQPUFlavorList
    """

    return sync_detailed(
        client=client,
        compatible_with_framework=compatible_with_framework,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    compatible_with_framework: str | Unset = UNSET,
) -> Response[CapabilityQPUFlavorList]:
    """Return available QPU flavors in the current region

    Args:
        compatible_with_framework (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CapabilityQPUFlavorList]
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
) -> CapabilityQPUFlavorList | None:
    """Return available QPU flavors in the current region

    Args:
        compatible_with_framework (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CapabilityQPUFlavorList
    """

    return (
        await asyncio_detailed(
            client=client,
            compatible_with_framework=compatible_with_framework,
        )
    ).parsed
