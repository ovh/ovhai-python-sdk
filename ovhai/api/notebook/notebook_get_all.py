from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.notebook_list import NotebookList
from ...models.order import Order
from ...ovhai_types import UNSET, Response, Unset


def _get_kwargs(
    *,
    page: int | None | Unset = UNSET,
    size: int | None | Unset = UNSET,
    order: Order | Unset = UNSET,
    sort: None | str | Unset = UNSET,
    updated_after: int | None | Unset = UNSET,
    updated_before: int | None | Unset = UNSET,
    with_spark: bool | Unset = UNSET,
    status_state: list[str] | Unset = UNSET,
    user_name: None | str | Unset = UNSET,
    label_selector: None | str | Unset = UNSET,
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

    params["withSpark"] = with_spark

    json_status_state: list[str] | Unset = UNSET
    if not isinstance(status_state, Unset):
        json_status_state = status_state

    params["statusState"] = json_status_state

    json_user_name: None | str | Unset
    if isinstance(user_name, Unset):
        json_user_name = UNSET
    else:
        json_user_name = user_name
    params["userName"] = json_user_name

    json_label_selector: None | str | Unset
    if isinstance(label_selector, Unset):
        json_label_selector = UNSET
    else:
        json_label_selector = label_selector
    params["labelSelector"] = json_label_selector

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/notebook",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | NotebookList | None:
    if response.status_code == 200:
        response_200 = NotebookList.from_dict(response.json())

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
) -> Response[Error | NotebookList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: int | None | Unset = UNSET,
    size: int | None | Unset = UNSET,
    order: Order | Unset = UNSET,
    sort: None | str | Unset = UNSET,
    updated_after: int | None | Unset = UNSET,
    updated_before: int | None | Unset = UNSET,
    with_spark: bool | Unset = UNSET,
    status_state: list[str] | Unset = UNSET,
    user_name: None | str | Unset = UNSET,
    label_selector: None | str | Unset = UNSET,
) -> Response[Error | NotebookList]:
    """Paginated list of notebooks

    Args:
        page (int | None | Unset): page index in the result set
        size (int | None | Unset): page size
        order (Order | Unset):
        sort (None | str | Unset): sort the result set with field Example: status.state.
        updated_after (int | None | Unset): unix timestamp to filter results updated after
        updated_before (int | None | Unset): unix timestamp to filter results updated before
        with_spark (bool | Unset): whether or not to include spark notebooks in the returned list
        status_state (list[str] | Unset): status to filter
        user_name (None | str | Unset): user to filter
        label_selector (None | str | Unset): Label selector used to filter (e.g.
            'notebook_name=spell_book')

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | NotebookList]
    """

    kwargs = _get_kwargs(
        page=page,
        size=size,
        order=order,
        sort=sort,
        updated_after=updated_after,
        updated_before=updated_before,
        with_spark=with_spark,
        status_state=status_state,
        user_name=user_name,
        label_selector=label_selector,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    page: int | None | Unset = UNSET,
    size: int | None | Unset = UNSET,
    order: Order | Unset = UNSET,
    sort: None | str | Unset = UNSET,
    updated_after: int | None | Unset = UNSET,
    updated_before: int | None | Unset = UNSET,
    with_spark: bool | Unset = UNSET,
    status_state: list[str] | Unset = UNSET,
    user_name: None | str | Unset = UNSET,
    label_selector: None | str | Unset = UNSET,
) -> Error | NotebookList | None:
    """Paginated list of notebooks

    Args:
        page (int | None | Unset): page index in the result set
        size (int | None | Unset): page size
        order (Order | Unset):
        sort (None | str | Unset): sort the result set with field Example: status.state.
        updated_after (int | None | Unset): unix timestamp to filter results updated after
        updated_before (int | None | Unset): unix timestamp to filter results updated before
        with_spark (bool | Unset): whether or not to include spark notebooks in the returned list
        status_state (list[str] | Unset): status to filter
        user_name (None | str | Unset): user to filter
        label_selector (None | str | Unset): Label selector used to filter (e.g.
            'notebook_name=spell_book')

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | NotebookList
    """

    return sync_detailed(
        client=client,
        page=page,
        size=size,
        order=order,
        sort=sort,
        updated_after=updated_after,
        updated_before=updated_before,
        with_spark=with_spark,
        status_state=status_state,
        user_name=user_name,
        label_selector=label_selector,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: int | None | Unset = UNSET,
    size: int | None | Unset = UNSET,
    order: Order | Unset = UNSET,
    sort: None | str | Unset = UNSET,
    updated_after: int | None | Unset = UNSET,
    updated_before: int | None | Unset = UNSET,
    with_spark: bool | Unset = UNSET,
    status_state: list[str] | Unset = UNSET,
    user_name: None | str | Unset = UNSET,
    label_selector: None | str | Unset = UNSET,
) -> Response[Error | NotebookList]:
    """Paginated list of notebooks

    Args:
        page (int | None | Unset): page index in the result set
        size (int | None | Unset): page size
        order (Order | Unset):
        sort (None | str | Unset): sort the result set with field Example: status.state.
        updated_after (int | None | Unset): unix timestamp to filter results updated after
        updated_before (int | None | Unset): unix timestamp to filter results updated before
        with_spark (bool | Unset): whether or not to include spark notebooks in the returned list
        status_state (list[str] | Unset): status to filter
        user_name (None | str | Unset): user to filter
        label_selector (None | str | Unset): Label selector used to filter (e.g.
            'notebook_name=spell_book')

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | NotebookList]
    """

    kwargs = _get_kwargs(
        page=page,
        size=size,
        order=order,
        sort=sort,
        updated_after=updated_after,
        updated_before=updated_before,
        with_spark=with_spark,
        status_state=status_state,
        user_name=user_name,
        label_selector=label_selector,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page: int | None | Unset = UNSET,
    size: int | None | Unset = UNSET,
    order: Order | Unset = UNSET,
    sort: None | str | Unset = UNSET,
    updated_after: int | None | Unset = UNSET,
    updated_before: int | None | Unset = UNSET,
    with_spark: bool | Unset = UNSET,
    status_state: list[str] | Unset = UNSET,
    user_name: None | str | Unset = UNSET,
    label_selector: None | str | Unset = UNSET,
) -> Error | NotebookList | None:
    """Paginated list of notebooks

    Args:
        page (int | None | Unset): page index in the result set
        size (int | None | Unset): page size
        order (Order | Unset):
        sort (None | str | Unset): sort the result set with field Example: status.state.
        updated_after (int | None | Unset): unix timestamp to filter results updated after
        updated_before (int | None | Unset): unix timestamp to filter results updated before
        with_spark (bool | Unset): whether or not to include spark notebooks in the returned list
        status_state (list[str] | Unset): status to filter
        user_name (None | str | Unset): user to filter
        label_selector (None | str | Unset): Label selector used to filter (e.g.
            'notebook_name=spell_book')

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | NotebookList
    """

    return (
        await asyncio_detailed(
            client=client,
            page=page,
            size=size,
            order=order,
            sort=sort,
            updated_after=updated_after,
            updated_before=updated_before,
            with_spark=with_spark,
            status_state=status_state,
            user_name=user_name,
            label_selector=label_selector,
        )
    ).parsed
