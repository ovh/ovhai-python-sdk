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
    command: list[str],
    stderr: bool | Unset = True,
    stdout: bool | Unset = True,
    stdin: bool | Unset = False,
    tty: bool | Unset = False,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_command = command

    params["command"] = json_command

    params["stderr"] = stderr

    params["stdout"] = stdout

    params["stdin"] = stdin

    params["tty"] = tty

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/job/{id}/exec".format(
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
    command: list[str],
    stderr: bool | Unset = True,
    stdout: bool | Unset = True,
    stdin: bool | Unset = False,
    tty: bool | Unset = False,
) -> Response[Any | Error]:
    """Execute a command inside the job

    Args:
        id (UUID):
        command (list[str]): command is the remote command to execute, not executed within a shell
        stderr (bool | Unset): redirect the standard error stream of the job for this call
            Default: True.
        stdout (bool | Unset): redirect the standard output stream of the job for this call
            Default: True.
        stdin (bool | Unset): redirect the standard input stream of the job for this call Default:
            False.
        tty (bool | Unset): TTY if true indicates that a tty will be allocated for the exec call,
            client need to upgrade to websocket Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        command=command,
        stderr=stderr,
        stdout=stdout,
        stdin=stdin,
        tty=tty,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    command: list[str],
    stderr: bool | Unset = True,
    stdout: bool | Unset = True,
    stdin: bool | Unset = False,
    tty: bool | Unset = False,
) -> Any | Error | None:
    """Execute a command inside the job

    Args:
        id (UUID):
        command (list[str]): command is the remote command to execute, not executed within a shell
        stderr (bool | Unset): redirect the standard error stream of the job for this call
            Default: True.
        stdout (bool | Unset): redirect the standard output stream of the job for this call
            Default: True.
        stdin (bool | Unset): redirect the standard input stream of the job for this call Default:
            False.
        tty (bool | Unset): TTY if true indicates that a tty will be allocated for the exec call,
            client need to upgrade to websocket Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        id=id,
        client=client,
        command=command,
        stderr=stderr,
        stdout=stdout,
        stdin=stdin,
        tty=tty,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    command: list[str],
    stderr: bool | Unset = True,
    stdout: bool | Unset = True,
    stdin: bool | Unset = False,
    tty: bool | Unset = False,
) -> Response[Any | Error]:
    """Execute a command inside the job

    Args:
        id (UUID):
        command (list[str]): command is the remote command to execute, not executed within a shell
        stderr (bool | Unset): redirect the standard error stream of the job for this call
            Default: True.
        stdout (bool | Unset): redirect the standard output stream of the job for this call
            Default: True.
        stdin (bool | Unset): redirect the standard input stream of the job for this call Default:
            False.
        tty (bool | Unset): TTY if true indicates that a tty will be allocated for the exec call,
            client need to upgrade to websocket Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        command=command,
        stderr=stderr,
        stdout=stdout,
        stdin=stdin,
        tty=tty,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    command: list[str],
    stderr: bool | Unset = True,
    stdout: bool | Unset = True,
    stdin: bool | Unset = False,
    tty: bool | Unset = False,
) -> Any | Error | None:
    """Execute a command inside the job

    Args:
        id (UUID):
        command (list[str]): command is the remote command to execute, not executed within a shell
        stderr (bool | Unset): redirect the standard error stream of the job for this call
            Default: True.
        stdout (bool | Unset): redirect the standard output stream of the job for this call
            Default: True.
        stdin (bool | Unset): redirect the standard input stream of the job for this call Default:
            False.
        tty (bool | Unset): TTY if true indicates that a tty will be allocated for the exec call,
            client need to upgrade to websocket Default: False.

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
            command=command,
            stderr=stderr,
            stdout=stdout,
            stdin=stdin,
            tty=tty,
        )
    ).parsed
