from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.account import Account
from .apis.campaigns import Campaigns
from .apis.custom_data_dataset_api import CustomDataDatasetApi
from .apis.custom_data_query_api import CustomDataQueryApi
from .apis.custom_data_schema_api import CustomDataSchemaApi
from .apis.custom_events import CustomEvents
from .apis.ete import Ete
from .apis.footer import Footer
from .apis.form import Form
from .apis.header import Header
from .apis.image import Image
from .apis.list_api import ListApi
from .apis.logo import Logo
from .apis.media import Media
from .apis.medialink import Medialink
from .apis.message import Message
from .apis.page import Page
from .apis.program import Program
from .apis.seokeywords import Seokeywords
from .apis.seoreport import Seoreport
from .apis.subscription import Subscription
from .apis.token import Token
from .apis.ucl import Ucl
from .apis.user import User
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseActOnClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    BearerAuthScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class ActOnClient(BaseActOnClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sec0: str | Callable[[], str] | None = None,
        bearer_auth: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sec0=ApiKeyHeaderScheme("Authorization", sec0) if sec0 is not None else UnconfiguredAuthScheme("sec0"),
            bearer_auth=(
                BearerAuthScheme(bearer_auth) if bearer_auth is not None else UnconfiguredAuthScheme("bearer_auth")
            ),
        )

    @cached_property
    def account(self) -> Account:
        return Account(self._raw_client, self._server, self._auth)

    @cached_property
    def campaigns(self) -> Campaigns:
        return Campaigns(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_data_dataset_api(self) -> CustomDataDatasetApi:
        return CustomDataDatasetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_data_query_api(self) -> CustomDataQueryApi:
        return CustomDataQueryApi(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_data_schema_api(self) -> CustomDataSchemaApi:
        return CustomDataSchemaApi(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_events(self) -> CustomEvents:
        return CustomEvents(self._raw_client, self._server, self._auth)

    @cached_property
    def ete(self) -> Ete:
        return Ete(self._raw_client, self._server, self._auth)

    @cached_property
    def footer(self) -> Footer:
        return Footer(self._raw_client, self._server, self._auth)

    @cached_property
    def form(self) -> Form:
        return Form(self._raw_client, self._server, self._auth)

    @cached_property
    def header(self) -> Header:
        return Header(self._raw_client, self._server, self._auth)

    @cached_property
    def image(self) -> Image:
        return Image(self._raw_client, self._server, self._auth)

    @cached_property
    def list_api(self) -> ListApi:
        return ListApi(self._raw_client, self._server, self._auth)

    @cached_property
    def logo(self) -> Logo:
        return Logo(self._raw_client, self._server, self._auth)

    @cached_property
    def media(self) -> Media:
        return Media(self._raw_client, self._server, self._auth)

    @cached_property
    def medialink(self) -> Medialink:
        return Medialink(self._raw_client, self._server, self._auth)

    @cached_property
    def message(self) -> Message:
        return Message(self._raw_client, self._server, self._auth)

    @cached_property
    def page(self) -> Page:
        return Page(self._raw_client, self._server, self._auth)

    @cached_property
    def program(self) -> Program:
        return Program(self._raw_client, self._server, self._auth)

    @cached_property
    def seokeywords(self) -> Seokeywords:
        return Seokeywords(self._raw_client, self._server, self._auth)

    @cached_property
    def seoreport(self) -> Seoreport:
        return Seoreport(self._raw_client, self._server, self._auth)

    @cached_property
    def subscription(self) -> Subscription:
        return Subscription(self._raw_client, self._server, self._auth)

    @cached_property
    def token(self) -> Token:
        return Token(self._raw_client, self._server, self._auth)

    @cached_property
    def ucl(self) -> Ucl:
        return Ucl(self._raw_client, self._server, self._auth)

    @cached_property
    def user(self) -> User:
        return User(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = ActOnClient
