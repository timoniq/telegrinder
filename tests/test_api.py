import pytest
from msgspex import decoder

from telegrinder.api.api import API, Token
from telegrinder.api.error import APIError
from telegrinder.api.response import APIResponse
from telegrinder.types.objects import BotFullInfo

from .test_utils import with_mocked_api

API_ERROR_RESPONSE = {"ok": False, "error_code": 404, "description": "Not Found"}

GET_ME_RAW_RESPONSE = """
{
  "ok": true,
  "result": {
    "id": 55732494,
    "is_bot": true,
    "first_name": "Cute",
    "username": "cute123_bot",
    "can_join_groups": true,
    "can_read_all_group_messages": false,
    "supports_inline_queries": true,
    "supports_guest_queries": false,
    "needs_inline_query_location": false,
    "can_connect_to_business": false,
    "has_main_web_app": true,
    "has_topics_enabled": true,
    "allows_users_to_create_topics": false,
    "has_topic_sidebar": true,
    "can_manage_bots": false,
    "supports_join_request_queries": true,
    "active_usernames": ["telegrinder"],
    "inline_query_placeholder": null
  }
}
"""
GET_ME_USER_DICT = decoder.decode(GET_ME_RAW_RESPONSE, type=dict)
GET_ME_API_RESPONSE = decoder.decode(GET_ME_RAW_RESPONSE, type=APIResponse).to_result()
GET_ME_USER_MODEL = decoder.decode(GET_ME_API_RESPONSE.unwrap(), type=BotFullInfo)


@pytest.mark.asyncio()
@with_mocked_api(GET_ME_RAW_RESPONSE)
async def test_get_me_raw(api: API):
    raw_me = await api.request_raw("getMe")

    assert raw_me
    assert raw_me == GET_ME_API_RESPONSE
    assert raw_me.unwrap() == GET_ME_API_RESPONSE.unwrap()


@pytest.mark.asyncio()
@with_mocked_api(GET_ME_RAW_RESPONSE)
async def test_get_me_method(api: API):
    me = await api.get_me()

    assert me
    assert me.unwrap() == GET_ME_USER_MODEL
    assert me.unwrap().id == 55732494
    assert me.unwrap().first_name == "Cute"
    assert me.unwrap().is_bot == True


@pytest.mark.asyncio()
@with_mocked_api(GET_ME_USER_DICT)
async def test_api_request_method(api: API):
    response = await api.request("getMe")

    assert response
    assert response.unwrap() == GET_ME_USER_DICT["result"]
    assert isinstance(response.value, dict)
    assert response.value["id"] == GET_ME_USER_DICT["result"]["id"]
    assert response.value["first_name"] == GET_ME_USER_DICT["result"]["first_name"]
    assert response.value["is_bot"] == GET_ME_USER_DICT["result"]["is_bot"]


@pytest.mark.asyncio()
@with_mocked_api(API_ERROR_RESPONSE)
async def test_api_error(api: API):
    response = await api.request("someMethod")

    assert not response
    assert isinstance(response.error, APIError)
    assert response.error.code == 404
    assert response.error.error == "Not Found"
    with pytest.raises(APIError, match="Not Found"):
        response.unwrap()


@pytest.mark.asyncio()
@with_mocked_api(None)
async def test_api_id(api: API):
    assert api.id == 123


@pytest.mark.asyncio()
@with_mocked_api(None)
async def test_api_token(api: API):
    assert api.token == Token("123:ABCdef")


@pytest.mark.asyncio()
@with_mocked_api(b"somefile")
async def test_download_file(api: API):
    result = await api.download_file("cool_file")
    assert result
    assert result.unwrap() == b"somefile"
