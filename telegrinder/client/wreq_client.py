import dataclasses
import datetime
import pathlib
import platform
import types
import typing
from contextlib import suppress
from http import HTTPStatus

import certifi
from nodnod.utils.aio import awaitable_noop
from wreq import DnsOptions, TlsVersion, exceptions, wreq

from telegrinder.__meta__ import __version__
from telegrinder.client.abc import ABCClient, Response
from telegrinder.modules import json
from telegrinder.tools.fullname import fullname

if typing.TYPE_CHECKING:
    from wreq.wreq import ClientConfig, Request

type BodyGen = types.GeneratorType[bytes, str, typing.Any] | types.AsyncGeneratorType[bytes, str]
type Data = str | bytes | typing.Mapping[str, typing.Any] | wreq.Multipart | BodyGen
type Method = typing.Literal["GET", "HEAD", "POST", "PUT", "DELETE", "OPTIONS", "TRACE", "PATCH"]

_METHODS_MAP: typing.Final[dict[Method, wreq.Method]] = {
    "GET": wreq.Method.GET,
    "HEAD": wreq.Method.HEAD,
    "POST": wreq.Method.POST,
    "PUT": wreq.Method.PUT,
    "DELETE": wreq.Method.DELETE,
    "OPTIONS": wreq.Method.OPTIONS,
    "TRACE": wreq.Method.TRACE,
    "PATCH": wreq.Method.PATCH,
}
USER_AGENT: typing.Final = "{}/{}; Telegrinder/{}".format(
    platform.python_implementation(),
    platform.python_version(),
    __version__,
)
DEFAULT_CONNECTION_TIMEOUT: typing.Final = datetime.timedelta(seconds=60)
DEFAULT_READ_TIMEOUT: typing.Final = datetime.timedelta(seconds=60)
DEFAULT_TIMEOUT: typing.Final = datetime.timedelta(seconds=60)
DEFAULT_HTTP2_MAX_RETRIES: typing.Final = 10
DEFAULT_ZSTD: typing.Final = False
DEFAULT_GZIP: typing.Final = True
DEFAULT_VERIFY: typing.Final = pathlib.Path(certifi.where())
DEFAULT_ALLOW_REDIRECTS: typing.Final = True
DEFAULT_HTTP2_ONLY: typing.Final = True
DEFAULT_TCP_KEEPALIVE_TIME: typing.Final = datetime.timedelta(seconds=60)
DEFAULT_TCP_KEEPALIVE_INTERVAL: typing.Final = datetime.timedelta(seconds=15)
DEFAULT_TCP_KEEPALIVE_RETRIES: typing.Final = 4
DEFAULT_TCP_USER_TIMEOUT: typing.Final = (
    DEFAULT_TCP_KEEPALIVE_TIME + DEFAULT_TCP_KEEPALIVE_INTERVAL
) * DEFAULT_TCP_KEEPALIVE_RETRIES
DEFAULT_TCP_REUSEADDR: typing.Final = True
DEFAULT_CONNECTION_POOL_IDLE_TIMEOUT: typing.Final = datetime.timedelta(seconds=60)
DEFAULT_CONNECTION_POOL_CONNECTIONS: typing.Final = 32
CONNECTION_POOL_MAX_SIZE: typing.Final = DEFAULT_CONNECTION_POOL_CONNECTIONS * 2
DEFAULT_TLS_MIN_VERSION: typing.Final = TlsVersion.TLS_1_3
DEFAULT_TLS_MAX_VERSION: typing.Final = DEFAULT_TLS_MIN_VERSION
DEFAULT_REQUEST_HTTP_VERSION: typing.Final = wreq.Version.HTTP_2


@dataclasses.dataclass(frozen=True, slots=True)
class WreqMultipartBuilder:
    parts: list[wreq.Part] = dataclasses.field(default_factory=list[wreq.Part])

    def add_field(
        self,
        name: str,
        value: typing.Any,
        /,
        *,
        filename: str | None = None,
    ) -> None:
        self.parts.append(wreq.Part(name, value, filename=filename))

    def build(self) -> wreq.Multipart:
        return wreq.Multipart(*self.parts)


class WreqClient(ABCClient):
    __slots__ = ("_request_version", "_request_zstd", "_request_gzip", "_timeout", "_client")

    CONNECTION_TIMEOUT_ERRORS: typing.ClassVar = (
        TimeoutError,
        exceptions.TimeoutError,
    )
    CLIENT_CONNECTION_ERRORS: typing.ClassVar = (
        exceptions.ConnectionError,
        exceptions.ProxyConnectionError,
        exceptions.ConnectionResetError,
        exceptions.RequestError,
    )

    def __init__(
        self,
        *,
        request_version: wreq.Version = DEFAULT_REQUEST_HTTP_VERSION,
        request_zstd: bool = DEFAULT_ZSTD,
        request_gzip: bool = DEFAULT_GZIP,
        use_system_dns: bool = True,
        **params: typing.Unpack[ClientConfig],
    ) -> None:
        """Default client built on `wreq`.

        :param use_system_dns: Whether to use the system DNS resolver via `wreq.DnsOptions`. When False, \
        the hickory DNS resolver is used. This parameter is used if `dns_options` parameter was not provided.
        """
        params.setdefault("user_agent", USER_AGENT)
        params.setdefault("connect_timeout", DEFAULT_CONNECTION_TIMEOUT)
        params.setdefault("read_timeout", DEFAULT_READ_TIMEOUT)
        params.setdefault("tls_verify", DEFAULT_VERIFY)
        params.setdefault("http2_only", DEFAULT_HTTP2_ONLY)
        params.setdefault("zstd", DEFAULT_ZSTD)
        params.setdefault("gzip", DEFAULT_GZIP)
        params.setdefault("tcp_keepalive", DEFAULT_TCP_KEEPALIVE_TIME)
        params.setdefault("tcp_keepalive_interval", DEFAULT_TCP_KEEPALIVE_INTERVAL)
        params.setdefault("tcp_keepalive_retries", DEFAULT_TCP_KEEPALIVE_RETRIES)
        params.setdefault("tcp_user_timeout", DEFAULT_TCP_USER_TIMEOUT)
        params.setdefault("tcp_reuse_address", DEFAULT_TCP_REUSEADDR)
        params.setdefault("pool_idle_timeout", DEFAULT_CONNECTION_POOL_IDLE_TIMEOUT)
        params.setdefault("pool_max_idle_per_host", DEFAULT_CONNECTION_POOL_CONNECTIONS)
        params.setdefault("pool_max_size", CONNECTION_POOL_MAX_SIZE)
        params.setdefault("dns_options", DnsOptions(system_dns=use_system_dns))
        params.setdefault("tls_min_version", DEFAULT_TLS_MIN_VERSION)
        params.setdefault("tls_max_version", DEFAULT_TLS_MAX_VERSION)

        self._request_version = request_version
        self._request_zstd = request_zstd
        self._request_gzip = request_gzip
        self._timeout = params.setdefault("timeout", DEFAULT_TIMEOUT)
        self._client = wreq.Client(**params)

    def __repr__(self) -> str:
        return "<{}: {!r}, timeout={!r}>".format(
            fullname(self),
            self._client,
            self._timeout.total_seconds(),
        )

    def __del__(self) -> None:
        with suppress(Exception):
            self.close()

    @property
    def timeout(self) -> datetime.timedelta:
        return self._timeout

    @classmethod
    def multipart_form_builder(cls) -> WreqMultipartBuilder:
        return WreqMultipartBuilder()

    async def request(
        self,
        url: str,
        method: Method = "GET",
        data: Data | None = None,
        **kwargs: typing.Unpack[Request],
    ) -> Response[wreq.Response]:
        kwargs.setdefault("version", self._request_version)
        kwargs.setdefault("zstd", self._request_zstd)
        kwargs.setdefault("gzip", self._request_gzip)

        if isinstance(timeout := kwargs.get("timeout"), int | float):
            kwargs["timeout"] = datetime.timedelta(seconds=timeout)

        if data is not None:
            if isinstance(data, wreq.Multipart):
                kwargs["multipart"] = data
            elif isinstance(data, typing.Mapping):
                kwargs["json"] = data
            else:
                kwargs["body"] = data

        if (json_body := kwargs.pop("json", None)) is not None:
            kwargs["body"] = json.dumpb(json_body) if not isinstance(json_body, bytes) else json_body

        async with self._client.request(method=_METHODS_MAP[method], url=url, **kwargs) as response:
            return Response(
                response=response,
                content=(await response.bytes()).tobytes(),
                status=HTTPStatus(response.status.as_int()),
            )

    async def request_text(
        self,
        url: str,
        method: Method = "GET",
        data: Data | None = None,
        **kwargs: typing.Unpack[Request],
    ) -> str:
        return await (await self.request(url, method, data=data, **kwargs)).response.text()

    async def request_bytes(
        self,
        url: str,
        method: Method = "GET",
        data: Data | None = None,
        **kwargs: typing.Unpack[Request],
    ) -> bytes:
        return (await self.request(url, method, data=data, **kwargs)).content

    async def request_content(
        self,
        url: str,
        method: Method = "GET",
        data: Data | None = None,
        **kwargs: typing.Unpack[Request],
    ) -> bytes:
        return await self.request_bytes(url=url, method=method, data=data, **kwargs)

    async def request_json(
        self,
        url: str,
        method: Method = "GET",
        data: Data | None = None,
        **kwargs: typing.Unpack[Request],
    ) -> dict[str, typing.Any]:
        return json.loads(await self.request_bytes(url=url, method=method, data=data, **kwargs))

    def close(self) -> typing.Awaitable[None]:
        self._client.close()
        return awaitable_noop()


__all__ = ("WreqClient", "WreqMultipartBuilder")
