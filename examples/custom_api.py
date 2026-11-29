import typing

from kungfu.library.monad.result import Error, Ok, Result

from telegrinder import Dispatch, LoopWrapper, Message, Polling, configure_dotenv
from telegrinder.api import API, Token
from telegrinder.api.error import APIError
from telegrinder.modules import setup_logger
from telegrinder.rules import Command
from telegrinder.types import BotFullInfo

configure_dotenv()


class DummyAPI(API):
    _cached_me: BotFullInfo | None = None

    async def get_me(self, **other: typing.Any) -> Result[BotFullInfo, APIError]:
        if self._cached_me is None:
            match await super().get_me(**other):
                case Ok(user):
                    self._cached_me = user
                case Error(_) as err:
                    return err
        return Ok(self._cached_me)


setup_logger()
api = DummyAPI(token=Token.from_env())
polling = Polling(api=api)
lw = LoopWrapper()
dp = Dispatch()


@dp.raw(Command("get_me"))
async def message_handler(message: Message) -> None:
    me = (await api.get_me()).unwrap()
    await message.reply(
        "Hello, my name is {}, my id is {}".format(
            me.first_name,
            me.id,
        )
    )


async def run_polling() -> None:
    async for updates in polling.listen():
        for update in updates:
            lw.add_task(dp.feed(api, update))


lw.add_task(run_polling())
lw.run()
