from __future__ import annotations

from typing import TypeAlias

from pydantic import BaseModel, ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UrlTemplate


class DefaultConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://api.actonsoftware.com"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class DefaultConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultCustomObjectsServiceCustomDataDatasetApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://api.actonsoftware.com/custom-objects"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class DefaultCustomObjectsServiceCustomDataDatasetApiConfigDict(TypedDict):
    base_url: NotRequired[str]


class ServerConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    default: DefaultConfig = Field(default_factory=DefaultConfig)
    default_custom_objects_service_custom_data_dataset_api: (
        DefaultCustomObjectsServiceCustomDataDatasetApiConfig
    ) = Field(default_factory=DefaultCustomObjectsServiceCustomDataDatasetApiConfig)

    @classmethod
    def coerce(cls, value: ServerConfigOrDict | None) -> ServerConfig:
        if isinstance(value, cls):
            return value
        return cls.model_validate(value if value is not None else {})


class ServerConfigDict(TypedDict):
    default: NotRequired[DefaultConfigDict]
    default_custom_objects_service_custom_data_dataset_api: NotRequired[
        DefaultCustomObjectsServiceCustomDataDatasetApiConfigDict
    ]


ServerConfigOrDict: TypeAlias = ServerConfig | ServerConfigDict
