from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.account import AsyncAccount
from .apis.campaigns import AsyncCampaigns
from .apis.custom_data_dataset_api import AsyncCustomDataDatasetApi
from .apis.custom_data_query_api import AsyncCustomDataQueryApi
from .apis.custom_data_schema_api import AsyncCustomDataSchemaApi
from .apis.custom_events import AsyncCustomEvents
from .apis.ete import AsyncEte
from .apis.footer import AsyncFooter
from .apis.form import AsyncForm
from .apis.header import AsyncHeader
from .apis.image import AsyncImage
from .apis.list_api import AsyncListApi
from .apis.logo import AsyncLogo
from .apis.media import AsyncMedia
from .apis.medialink import AsyncMedialink
from .apis.message import AsyncMessage
from .apis.page import AsyncPage
from .apis.program import AsyncProgram
from .apis.seokeywords import AsyncSeokeywords
from .apis.seoreport import AsyncSeoreport
from .apis.subscription import AsyncSubscription
from .apis.token import AsyncToken
from .apis.ucl import AsyncUcl
from .apis.user import AsyncUser
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseActOnClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncBearerAuthScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncActOnClient(BaseActOnClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sec0: str | Callable[[], Awaitable[str]] | None = None,
        bearer_auth: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "ActOnClient/2.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "2.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sec0 is None:
            sec0 = os.environ.get("ACT_ON_SEC0", "").strip() or None
        if bearer_auth is None:
            bearer_auth = os.environ.get("ACT_ON_BEARER_AUTH", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sec0=AsyncApiKeyHeaderScheme("Authorization", sec0) if sec0 is not None else UnconfiguredAuthScheme("sec0"),
            bearer_auth=(
                AsyncBearerAuthScheme(bearer_auth) if bearer_auth is not None else UnconfiguredAuthScheme("bearer_auth")
            ),
        )

    @cached_property
    def account(self) -> AsyncAccount:
        return AsyncAccount(self._raw_client, self._server, self._auth)

    @cached_property
    def campaigns(self) -> AsyncCampaigns:
        return AsyncCampaigns(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_data_dataset_api(self) -> AsyncCustomDataDatasetApi:
        return AsyncCustomDataDatasetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_data_query_api(self) -> AsyncCustomDataQueryApi:
        return AsyncCustomDataQueryApi(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_data_schema_api(self) -> AsyncCustomDataSchemaApi:
        return AsyncCustomDataSchemaApi(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_events(self) -> AsyncCustomEvents:
        return AsyncCustomEvents(self._raw_client, self._server, self._auth)

    @cached_property
    def ete(self) -> AsyncEte:
        return AsyncEte(self._raw_client, self._server, self._auth)

    @cached_property
    def footer(self) -> AsyncFooter:
        return AsyncFooter(self._raw_client, self._server, self._auth)

    @cached_property
    def form(self) -> AsyncForm:
        return AsyncForm(self._raw_client, self._server, self._auth)

    @cached_property
    def header(self) -> AsyncHeader:
        return AsyncHeader(self._raw_client, self._server, self._auth)

    @cached_property
    def image(self) -> AsyncImage:
        return AsyncImage(self._raw_client, self._server, self._auth)

    @cached_property
    def list_api(self) -> AsyncListApi:
        return AsyncListApi(self._raw_client, self._server, self._auth)

    @cached_property
    def logo(self) -> AsyncLogo:
        return AsyncLogo(self._raw_client, self._server, self._auth)

    @cached_property
    def media(self) -> AsyncMedia:
        return AsyncMedia(self._raw_client, self._server, self._auth)

    @cached_property
    def medialink(self) -> AsyncMedialink:
        return AsyncMedialink(self._raw_client, self._server, self._auth)

    @cached_property
    def message(self) -> AsyncMessage:
        return AsyncMessage(self._raw_client, self._server, self._auth)

    @cached_property
    def page(self) -> AsyncPage:
        return AsyncPage(self._raw_client, self._server, self._auth)

    @cached_property
    def program(self) -> AsyncProgram:
        return AsyncProgram(self._raw_client, self._server, self._auth)

    @cached_property
    def seokeywords(self) -> AsyncSeokeywords:
        return AsyncSeokeywords(self._raw_client, self._server, self._auth)

    @cached_property
    def seoreport(self) -> AsyncSeoreport:
        return AsyncSeoreport(self._raw_client, self._server, self._auth)

    @cached_property
    def subscription(self) -> AsyncSubscription:
        return AsyncSubscription(self._raw_client, self._server, self._auth)

    @cached_property
    def token(self) -> AsyncToken:
        return AsyncToken(self._raw_client, self._server, self._auth)

    @cached_property
    def ucl(self) -> AsyncUcl:
        return AsyncUcl(self._raw_client, self._server, self._auth)

    @cached_property
    def user(self) -> AsyncUser:
        return AsyncUser(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncActOnClient
