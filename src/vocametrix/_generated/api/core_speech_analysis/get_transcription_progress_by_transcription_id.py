from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import UNSET, Response, Unset


def _get_kwargs(
    transcription_id: str,
    *,
    api_key: str | Unset = UNSET,
    audio_duration: float | Unset = UNSET,
    blob_url: str | Unset = UNSET,
    notify_email: str | Unset = UNSET,
    file_name: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["apiKey"] = api_key

    params["audioDuration"] = audio_duration

    params["blobUrl"] = blob_url

    params["notifyEmail"] = notify_email

    params["fileName"] = file_name

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/transcription-progress/{transcription_id}".format(
            transcription_id=quote(str(transcription_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | str | None:
    if response.status_code == 200:
        response_200 = response.text
        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | str]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    transcription_id: str,
    *,
    client: AuthenticatedClient,
    api_key: str | Unset = UNSET,
    audio_duration: float | Unset = UNSET,
    blob_url: str | Unset = UNSET,
    notify_email: str | Unset = UNSET,
    file_name: str | Unset = UNSET,
) -> Response[Any | str]:
    """Server-Sent Events (SSE) stream with the progress and the final result of a transcription job. It
    sends three named e…

    Args:
        transcription_id (str):
        api_key (str | Unset):
        audio_duration (float | Unset):
        blob_url (str | Unset):
        notify_email (str | Unset):
        file_name (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | str]
    """

    kwargs = _get_kwargs(
        transcription_id=transcription_id,
        api_key=api_key,
        audio_duration=audio_duration,
        blob_url=blob_url,
        notify_email=notify_email,
        file_name=file_name,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    transcription_id: str,
    *,
    client: AuthenticatedClient,
    api_key: str | Unset = UNSET,
    audio_duration: float | Unset = UNSET,
    blob_url: str | Unset = UNSET,
    notify_email: str | Unset = UNSET,
    file_name: str | Unset = UNSET,
) -> Any | str | None:
    """Server-Sent Events (SSE) stream with the progress and the final result of a transcription job. It
    sends three named e…

    Args:
        transcription_id (str):
        api_key (str | Unset):
        audio_duration (float | Unset):
        blob_url (str | Unset):
        notify_email (str | Unset):
        file_name (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | str
    """

    return sync_detailed(
        transcription_id=transcription_id,
        client=client,
        api_key=api_key,
        audio_duration=audio_duration,
        blob_url=blob_url,
        notify_email=notify_email,
        file_name=file_name,
    ).parsed


async def asyncio_detailed(
    transcription_id: str,
    *,
    client: AuthenticatedClient,
    api_key: str | Unset = UNSET,
    audio_duration: float | Unset = UNSET,
    blob_url: str | Unset = UNSET,
    notify_email: str | Unset = UNSET,
    file_name: str | Unset = UNSET,
) -> Response[Any | str]:
    """Server-Sent Events (SSE) stream with the progress and the final result of a transcription job. It
    sends three named e…

    Args:
        transcription_id (str):
        api_key (str | Unset):
        audio_duration (float | Unset):
        blob_url (str | Unset):
        notify_email (str | Unset):
        file_name (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | str]
    """

    kwargs = _get_kwargs(
        transcription_id=transcription_id,
        api_key=api_key,
        audio_duration=audio_duration,
        blob_url=blob_url,
        notify_email=notify_email,
        file_name=file_name,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    transcription_id: str,
    *,
    client: AuthenticatedClient,
    api_key: str | Unset = UNSET,
    audio_duration: float | Unset = UNSET,
    blob_url: str | Unset = UNSET,
    notify_email: str | Unset = UNSET,
    file_name: str | Unset = UNSET,
) -> Any | str | None:
    """Server-Sent Events (SSE) stream with the progress and the final result of a transcription job. It
    sends three named e…

    Args:
        transcription_id (str):
        api_key (str | Unset):
        audio_duration (float | Unset):
        blob_url (str | Unset):
        notify_email (str | Unset):
        file_name (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | str
    """

    return (
        await asyncio_detailed(
            transcription_id=transcription_id,
            client=client,
            api_key=api_key,
            audio_duration=audio_duration,
            blob_url=blob_url,
            notify_email=notify_email,
            file_name=file_name,
        )
    ).parsed
