from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.notebook_workspace_backup_retention_policy import (
    NotebookWorkspaceBackupRetentionPolicy,
)
from ...models.update_notebook_workspace_retention_policy_request import (
    UpdateNotebookWorkspaceRetentionPolicyRequest,
)
from ...ovhai_types import Response


def _get_kwargs(
    *,
    body: UpdateNotebookWorkspaceRetentionPolicyRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/capabilities/notebook/workspace-backup-retention-policy",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | NotebookWorkspaceBackupRetentionPolicy | None:
    if response.status_code == 200:
        response_200 = NotebookWorkspaceBackupRetentionPolicy.from_dict(response.json())

        return response_200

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
) -> Response[Error | NotebookWorkspaceBackupRetentionPolicy]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateNotebookWorkspaceRetentionPolicyRequest,
) -> Response[Error | NotebookWorkspaceBackupRetentionPolicy]:
    """Update notebook workspace backup retention policy for the project in connection context

    Args:
        body (UpdateNotebookWorkspaceRetentionPolicyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | NotebookWorkspaceBackupRetentionPolicy]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateNotebookWorkspaceRetentionPolicyRequest,
) -> Error | NotebookWorkspaceBackupRetentionPolicy | None:
    """Update notebook workspace backup retention policy for the project in connection context

    Args:
        body (UpdateNotebookWorkspaceRetentionPolicyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | NotebookWorkspaceBackupRetentionPolicy
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateNotebookWorkspaceRetentionPolicyRequest,
) -> Response[Error | NotebookWorkspaceBackupRetentionPolicy]:
    """Update notebook workspace backup retention policy for the project in connection context

    Args:
        body (UpdateNotebookWorkspaceRetentionPolicyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | NotebookWorkspaceBackupRetentionPolicy]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateNotebookWorkspaceRetentionPolicyRequest,
) -> Error | NotebookWorkspaceBackupRetentionPolicy | None:
    """Update notebook workspace backup retention policy for the project in connection context

    Args:
        body (UpdateNotebookWorkspaceRetentionPolicyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | NotebookWorkspaceBackupRetentionPolicy
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
