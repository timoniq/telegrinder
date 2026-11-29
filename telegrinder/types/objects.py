from __future__ import annotations

import secrets
import typing
from datetime import date

from kungfu.library import Sum
from msgspex.custom_types import Literal, Option, datetime, timedelta
from msgspex.model import UNSET, DefaultFactory, From, field
from msgspex.tools import is_none

from telegrinder.tools.magic.descriptors import magic_cached_property, magic_property
from telegrinder.types.date_time_format import DateTimeFormatSeq
from telegrinder.types.enums import *
from telegrinder.types.input_file import InputFile
from telegrinder.types.model import Model
from telegrinder.types.utils import default_parameter_as_option_for_field


class WidgetQueryType(Model, kw_only=True):
    """Base object `WidgetQueryType`, see the [documentation](https://core.telegram.org/bots/api#widgetquerytype).

    This object describes the type of a query from a widget. Currently, it can be one of
    - WidgetQueryTypeData
    - WidgetQueryTypeSignData
    - WidgetQueryTypeSentTransaction
    """


class TransactionPartner(Model, kw_only=True):
    """Base object `TransactionPartner`, see the [documentation](https://core.telegram.org/bots/api#transactionpartner).

    This object describes the source of a transaction, or its recipient for outgoing transactions. Currently, it can be one of
    - TransactionPartnerUser
    - TransactionPartnerChat
    - TransactionPartnerAffiliateProgram
    - TransactionPartnerFragment
    - TransactionPartnerTelegramAds
    - TransactionPartnerTelegramApi
    - TransactionPartnerOther
    """


class RichText(Model, kw_only=True):
    """Base object `RichText`, see the [documentation](https://core.telegram.org/bots/api#richtext).

    This object represents a rich formatted text. Currently, it can be either a String for plain text, an Array of RichText, or any of the following types:
    - RichTextBold
    - RichTextItalic
    - RichTextUnderline
    - RichTextStrikethrough
    - RichTextSpoiler
    - RichTextDateTime
    - RichTextTextMention
    - RichTextSubscript
    - RichTextSuperscript
    - RichTextMarked
    - RichTextCode
    - RichTextCustomEmoji
    - RichTextMathematicalExpression
    - RichTextUrl
    - RichTextEmailAddress
    - RichTextPhoneNumber
    - RichTextBankCardNumber
    - RichTextTonAddress
    - RichTextMention
    - RichTextHashtag
    - RichTextCashtag
    - RichTextBotCommand
    - RichTextButton
    - RichTextAnchor
    - RichTextAnchorLink
    - RichTextReference
    - RichTextReferenceLink
    """


class StoryAreaType(Model, kw_only=True):
    """Base object `StoryAreaType`, see the [documentation](https://core.telegram.org/bots/api#storyareatype).

    Describes the type of a clickable area on a story. Currently, it can be one of
    - StoryAreaTypeLocation
    - StoryAreaTypeSuggestedReaction
    - StoryAreaTypeLink
    - StoryAreaTypeWeather
    - StoryAreaTypeUniqueGift
    """


class RichBlock(Model, kw_only=True):
    """Base object `RichBlock`, see the [documentation](https://core.telegram.org/bots/api#richblock).

    This object represents a block in a rich formatted message. Currently, it can be any of the following types:
    - RichBlockParagraph
    - RichBlockSectionHeading
    - RichBlockPreformatted
    - RichBlockFooter
    - RichBlockDivider
    - RichBlockMathematicalExpression
    - RichBlockAnchor
    - RichBlockList
    - RichBlockBlockQuotation
    - RichBlockExpandableBlockQuotation
    - RichBlockPullQuotation
    - RichBlockCollage
    - RichBlockSlideshow
    - RichBlockTable
    - RichBlockDetails
    - RichBlockMap
    - RichBlockButtons
    - RichBlockAnimation
    - RichBlockAudio
    - RichBlockDocument
    - RichBlockPhoto
    - RichBlockVideo
    - RichBlockVoiceNote
    - RichBlockThinking
    """


class RevenueWithdrawalState(Model, kw_only=True):
    """Base object `RevenueWithdrawalState`, see the [documentation](https://core.telegram.org/bots/api#revenuewithdrawalstate).

    This object describes the state of a revenue withdrawal operation. Currently, it can be one of
    - RevenueWithdrawalStatePending
    - RevenueWithdrawalStateSucceeded
    - RevenueWithdrawalStateFailed
    """


class ReactionType(Model, kw_only=True):
    """Base object `ReactionType`, see the [documentation](https://core.telegram.org/bots/api#reactiontype).

    This object describes the type of a reaction. Currently, it can be one of
    - ReactionTypeEmoji
    - ReactionTypeCustomEmoji
    - ReactionTypePaid
    """


class PassportElementError(Model, kw_only=True):
    """Base object `PassportElementError`, see the [documentation](https://core.telegram.org/bots/api#passportelementerror).

    This object represents an error in the Telegram Passport element which was submitted that should be resolved by the user. It should be one of:
    - PassportElementErrorDataField
    - PassportElementErrorFrontSide
    - PassportElementErrorReverseSide
    - PassportElementErrorSelfie
    - PassportElementErrorFile
    - PassportElementErrorFiles
    - PassportElementErrorTranslationFile
    - PassportElementErrorTranslationFiles
    - PassportElementErrorUnspecified
    """


class PaidMedia(Model, kw_only=True):
    """Base object `PaidMedia`, see the [documentation](https://core.telegram.org/bots/api#paidmedia).

    This object describes paid media. Currently, it can be one of
    - PaidMediaLivePhoto
    - PaidMediaPhoto
    - PaidMediaPreview
    - PaidMediaVideo
    """


class OwnedGift(Model, kw_only=True):
    """Base object `OwnedGift`, see the [documentation](https://core.telegram.org/bots/api#ownedgift).

    This object describes a gift received and owned by a user or a chat. Currently, it can be one of
    - OwnedGiftRegular
    - OwnedGiftUnique
    """


class MessageOrigin(Model, kw_only=True):
    """Base object `MessageOrigin`, see the [documentation](https://core.telegram.org/bots/api#messageorigin).

    This object describes the origin of a message. It can be one of
    - MessageOriginUser
    - MessageOriginHiddenUser
    - MessageOriginChat
    - MessageOriginChannel
    """


class MaybeInaccessibleMessage(Model, kw_only=True):
    """Base object `MaybeInaccessibleMessage`, see the [documentation](https://core.telegram.org/bots/api#maybeinaccessiblemessage).

    This object describes a message that can be inaccessible to the bot. It can be one of
    - Message
    - InaccessibleMessage
    """


class MenuButton(Model, kw_only=True):
    """Base object `MenuButton`, see the [documentation](https://core.telegram.org/bots/api#menubutton).

    This object describes the bot's menu button in a private chat. It should be one of
    - MenuButtonCommands
    - MenuButtonWebApp
    - MenuButtonDefault
    If a menu button other than MenuButtonDefault is set for a private chat, then it is applied in the chat. Otherwise the default menu button is applied. By default, the menu button opens the list of bot commands.
    """


class InputMessageContent(Model, kw_only=True):
    """Base object `InputMessageContent`, see the [documentation](https://core.telegram.org/bots/api#inputmessagecontent).

    This object represents the content of a message to be sent as a result of an inline query. Telegram clients currently support the following types:
    - InputTextMessageContent
    - InputRichMessageContent
    - InputLocationMessageContent
    - InputVenueMessageContent
    - InputContactMessageContent
    - InputInvoiceMessageContent
    - InputWidgetMessageContent
    - InputSharedWidgetMessageContent
    """


class InputStoryContent(Model, kw_only=True):
    """Base object `InputStoryContent`, see the [documentation](https://core.telegram.org/bots/api#inputstorycontent).

    This object describes the content of a story to post. Currently, it can be one of
    - InputStoryContentPhoto
    - InputStoryContentVideo
    """


class InputRichBlock(Model, kw_only=True):
    """Base object `InputRichBlock`, see the [documentation](https://core.telegram.org/bots/api#inputrichblock).

    This object represents a block in a rich formatted message to be sent. Currently, it can be any of the following types:
    - InputRichBlockParagraph
    - InputRichBlockSectionHeading
    - InputRichBlockPreformatted
    - InputRichBlockFooter
    - InputRichBlockDivider
    - InputRichBlockMathematicalExpression
    - InputRichBlockAnchor
    - InputRichBlockList
    - InputRichBlockBlockQuotation
    - InputRichBlockExpandableBlockQuotation
    - InputRichBlockPullQuotation
    - InputRichBlockCollage
    - InputRichBlockSlideshow
    - InputRichBlockTable
    - InputRichBlockDetails
    - InputRichBlockMap
    - InputRichBlockButtons
    - InputRichBlockAnimation
    - InputRichBlockAudio
    - InputRichBlockDocument
    - InputRichBlockPhoto
    - InputRichBlockVideo
    - InputRichBlockVoiceNote
    - InputRichBlockThinking
    """


class InputProfilePhoto(Model, kw_only=True):
    """Base object `InputProfilePhoto`, see the [documentation](https://core.telegram.org/bots/api#inputprofilephoto).

    This object describes a profile photo to set. Currently, it can be one of
    - InputProfilePhotoStatic
    - InputProfilePhotoAnimated
    """


class InputPaidMedia(Model, kw_only=True):
    """Base object `InputPaidMedia`, see the [documentation](https://core.telegram.org/bots/api#inputpaidmedia).

    This object describes the paid media to be sent. Currently, it can be one of
    - InputPaidMediaLivePhoto
    - InputPaidMediaPhoto
    - InputPaidMediaVideo
    """


class InputPollOptionMedia(Model, kw_only=True):
    """Base object `InputPollOptionMedia`, see the [documentation](https://core.telegram.org/bots/api#inputpolloptionmedia).

    This object represents the content of a poll option to be sent. It should be one of
    - InputMediaAnimation
    - InputMediaLink
    - InputMediaLivePhoto
    - InputMediaLocation
    - InputMediaPhoto
    - InputMediaSticker
    - InputMediaVenue
    - InputMediaVideo
    """


class InputMedia(Model, kw_only=True):
    """Base object `InputMedia`, see the [documentation](https://core.telegram.org/bots/api#inputmedia).

    This object represents the content of a media message to be sent. It should be one of
    - InputMediaAnimation
    - InputMediaAudio
    - InputMediaDocument
    - InputMediaLivePhoto
    - InputMediaPhoto
    - InputMediaVideo
    """


class InputPollMedia(Model, kw_only=True):
    """Base object `InputPollMedia`, see the [documentation](https://core.telegram.org/bots/api#inputpollmedia).

    This object represents the content of a poll description or a quiz explanation to be sent. It should be one of
    - InputMediaAnimation
    - InputMediaAudio
    - InputMediaDocument
    - InputMediaLivePhoto
    - InputMediaLocation
    - InputMediaPhoto
    - InputMediaVenue
    - InputMediaVideo
    """


class InlineQueryResult(Model, kw_only=True):
    """Base object `InlineQueryResult`, see the [documentation](https://core.telegram.org/bots/api#inlinequeryresult).

    This object represents one result of an inline query. Telegram clients currently support results of the following 20 types:
    - InlineQueryResultCachedAudio
    - InlineQueryResultCachedDocument
    - InlineQueryResultCachedGif
    - InlineQueryResultCachedMpeg4Gif
    - InlineQueryResultCachedPhoto
    - InlineQueryResultCachedSticker
    - InlineQueryResultCachedVideo
    - InlineQueryResultCachedVoice
    - InlineQueryResultArticle
    - InlineQueryResultAudio
    - InlineQueryResultContact
    - InlineQueryResultGame
    - InlineQueryResultDocument
    - InlineQueryResultGif
    - InlineQueryResultLocation
    - InlineQueryResultMpeg4Gif
    - InlineQueryResultPhoto
    - InlineQueryResultVenue
    - InlineQueryResultVideo
    - InlineQueryResultVoice
    Note: All URLs passed in inline query results will be available to end users and therefore must be assumed to be public.
    """


class EmojiType(Model, kw_only=True):
    """Base object `EmojiType`, see the [documentation](https://core.telegram.org/bots/api#emojitype).

    This object describes an emoji. Currently, it can be one of
    - EmojiTypeEmoji
    - EmojiTypeCustomEmoji
    """


class ChatShareTheme(Model, kw_only=True):
    """Base object `ChatShareTheme`, see the [documentation](https://core.telegram.org/bots/api#chatsharetheme).

    This object describes the theme of the screen for sharing a link to a user or a chat. Currently, it can be one of
    - ChatShareThemeEmoji
    - ChatShareThemeUniqueGift
    """


class ChatMember(Model, kw_only=True):
    """Base object `ChatMember`, see the [documentation](https://core.telegram.org/bots/api#chatmember).

    This object contains information about one member of a chat. Currently, the following 6 types of chat members are supported:
    - ChatMemberOwner
    - ChatMemberAdministrator
    - ChatMemberMember
    - ChatMemberRestricted
    - ChatMemberLeft
    - ChatMemberBanned
    """


class ChatBoostSource(Model, kw_only=True):
    """Base object `ChatBoostSource`, see the [documentation](https://core.telegram.org/bots/api#chatboostsource).

    This object describes the source of a chat boost. It can be one of
    - ChatBoostSourcePremium
    - ChatBoostSourceGiftCode
    - ChatBoostSourceGiveaway
    """


class BotCommandScope(Model, kw_only=True):
    """Base object `BotCommandScope`, see the [documentation](https://core.telegram.org/bots/api#botcommandscope).

    This object represents the scope to which bot commands are applied. Currently, the following 7 scopes are supported:
    - BotCommandScopeDefault
    - BotCommandScopeAllPrivateChats
    - BotCommandScopeAllGroupChats
    - BotCommandScopeAllChatAdministrators
    - BotCommandScopeChat
    - BotCommandScopeChatAdministrators
    - BotCommandScopeChatMember
    """


class BackgroundType(Model, kw_only=True):
    """Base object `BackgroundType`, see the [documentation](https://core.telegram.org/bots/api#backgroundtype).

    This object describes the type of a background. Currently, it can be one of
    - BackgroundTypeFill
    - BackgroundTypeWallpaper
    - BackgroundTypePattern
    - BackgroundTypeChatTheme
    """


class BackgroundFill(Model, kw_only=True):
    """Base object `BackgroundFill`, see the [documentation](https://core.telegram.org/bots/api#backgroundfill).

    This object describes the way a background is filled based on the selected colors. Currently, it can be one of
    - BackgroundFillSolid
    - BackgroundFillGradient
    - BackgroundFillFreeformGradient
    """


class Update(Model, kw_only=True):
    """Object `Update`, see the [documentation](https://core.telegram.org/bots/api#update).

    This object represents an incoming update.
    At most one of the optional fields can be present in any given update.
    """

    update_id: int = field()
    """The update's unique identifier. Update identifiers start from a certain
    positive number and increase sequentially. This identifier becomes especially
    handy if you're using webhooks, since it allows you to ignore repeated updates
    or to restore the correct update sequence, should they get out of order.
    If there are no new updates for at least a week, then identifier of the next
    update will be chosen randomly instead of sequentially."""

    message: Option[Message] = field(default=..., converter=From["Message | None"])
    """Optional. New incoming message of any kind - text, photo, sticker, etc."""

    edited_message: Option[Message] = field(default=..., converter=From["Message | None"])
    """Optional. New version of a message that is known to the bot and was edited.
    This update may at times be triggered by changes to message fields that are
    either unavailable or not actively used by your bot."""

    channel_post: Option[Message] = field(default=..., converter=From["Message | None"])
    """Optional. New incoming channel post of any kind - text, photo, sticker,
    etc."""

    edited_channel_post: Option[Message] = field(default=..., converter=From["Message | None"])
    """Optional. New version of a channel post that is known to the bot and was edited.
    This update may at times be triggered by changes to message fields that are
    either unavailable or not actively used by your bot."""

    business_connection: Option[BusinessConnection] = field(default=..., converter=From["BusinessConnection | None"])
    """Optional. The bot was connected to or disconnected from a business account,
    or a user edited an existing connection with the bot."""

    business_message: Option[Message] = field(default=..., converter=From["Message | None"])
    """Optional. New message from a connected business account."""

    edited_business_message: Option[Message] = field(default=..., converter=From["Message | None"])
    """Optional. New version of a message from a connected business account."""

    deleted_business_messages: Option[BusinessMessagesDeleted] = field(
        default=..., converter=From["BusinessMessagesDeleted | None"]
    )
    """Optional. Messages were deleted from a connected business account."""

    guest_message: Option[Message] = field(default=..., converter=From["Message | None"])
    """Optional. New guest message. The bot can use the field Message.guest_query_id
    and the method answerGuestQuery to send a message in response."""

    message_reaction: Option[MessageReactionUpdated] = field(
        default=..., converter=From["MessageReactionUpdated | None"]
    )
    """Optional. A reaction to a message was changed by a user. The bot must be an
    administrator in the chat and must explicitly specify `message_reaction`
    in the list of allowed_updates to receive these updates. The update isn't
    received for reactions set by bots."""

    message_reaction_count: Option[MessageReactionCountUpdated] = field(
        default=..., converter=From["MessageReactionCountUpdated | None"]
    )
    """Optional. Reactions to a message with anonymous reactions were changed.
    The bot must be an administrator in the chat and must explicitly specify
    `message_reaction_count` in the list of allowed_updates to receive these
    updates. The updates are grouped and can be sent with delay up to a few minutes."""

    inline_query: Option[InlineQuery] = field(default=..., converter=From["InlineQuery | None"])
    """Optional. New incoming inline query."""

    chosen_inline_result: Option[ChosenInlineResult] = field(default=..., converter=From["ChosenInlineResult | None"])
    """Optional. The result of an inline query that was chosen by a user and sent
    to their chat partner. Please see our documentation on the feedback collecting
    for details on how to enable these updates for your bot. The updates can also
    be enabled using the parameter inline_feedback_share_denominator of
    the method setMySettings."""

    callback_query: Option[CallbackQuery] = field(default=..., converter=From["CallbackQuery | None"])
    """Optional. New incoming callback query."""

    widget_query: Option[WidgetQuery] = field(default=..., converter=From["WidgetQuery | None"])
    """Optional. New incoming query from a widget in a message sent by the bot or
    via the bot."""

    shared_widget_query: Option[SharedWidgetQuery] = field(default=..., converter=From["SharedWidgetQuery | None"])
    """Optional. New incoming query from a forwarded message with a shared widget."""

    shipping_query: Option[ShippingQuery] = field(default=..., converter=From["ShippingQuery | None"])
    """Optional. New incoming shipping query. Only for invoices with flexible
    price."""

    pre_checkout_query: Option[PreCheckoutQuery] = field(default=..., converter=From["PreCheckoutQuery | None"])
    """Optional. New incoming pre-checkout query. Contains full information
    about checkout."""

    purchased_paid_media: Option[PaidMediaPurchased] = field(default=..., converter=From["PaidMediaPurchased | None"])
    """Optional. A user purchased paid media with a non-empty payload sent by the
    bot in a non-channel chat."""

    poll: Option[Poll] = field(default=..., converter=From["Poll | None"])
    """Optional. New poll state. Bots receive only updates about manually stopped
    polls and polls, which are sent by the bot."""

    poll_answer: Option[PollAnswer] = field(default=..., converter=From["PollAnswer | None"])
    """Optional. A user changed their answer in a non-anonymous poll. Bots receive
    new votes only in polls that were sent by the bot itself."""

    my_chat_member: Option[ChatMemberUpdated] = field(default=..., converter=From["ChatMemberUpdated | None"])
    """Optional. The bot's chat member status was updated in a chat. For private
    chats, this update is received only when the bot is blocked or unblocked
    by the user."""

    chat_member: Option[ChatMemberUpdated] = field(default=..., converter=From["ChatMemberUpdated | None"])
    """Optional. A chat member's status was updated in a chat. The bot must be an
    administrator in the chat and must explicitly specify `chat_member` in
    the list of allowed_updates to receive these updates."""

    chat_join_request: Option[ChatJoinRequest] = field(default=..., converter=From["ChatJoinRequest | None"])
    """Optional. A request to join the chat has been sent. The bot must have the can_invite_users
    administrator right in the chat to receive these updates."""

    chat_boost: Option[ChatBoostUpdated] = field(default=..., converter=From["ChatBoostUpdated | None"])
    """Optional. A chat boost was added or changed. The bot must be an administrator
    in the chat to receive these updates."""

    removed_chat_boost: Option[ChatBoostRemoved] = field(default=..., converter=From["ChatBoostRemoved | None"])
    """Optional. A boost was removed from a chat. The bot must be an administrator
    in the chat to receive these updates."""

    managed_bot: Option[ManagedBotUpdated] = field(default=..., converter=From["ManagedBotUpdated | None"])
    """Optional. A new bot was created to be managed by the bot, or token or owner
    of a managed bot was changed."""

    subscription: Option[BotSubscriptionUpdated] = field(default=..., converter=From["BotSubscriptionUpdated | None"])
    """Optional. User payment subscription has changed."""

    stopped_message_generation: Option[MessageGenerationStopped] = field(
        default=..., converter=From["MessageGenerationStopped | None"]
    )
    """Optional. A user asked the bot to stop the generation of a message."""

    def __eq__(self, other: object, /) -> bool:
        if not isinstance(other, self.__class__):
            return NotImplemented
        return self.update_type == other.update_type

    @magic_cached_property
    def pair_incoming_update(self) -> tuple[UpdateType, Model]:
        """Pair of incoming update type and object."""
        key, value = next(iter(self.to_dict(exclude_fields={"update_id"}).items()))
        return UpdateType(key), value.unwrap()

    @magic_cached_property
    def update_type(self) -> UpdateType:
        """Incoming update type."""
        return self.pair_incoming_update[0]

    @magic_cached_property
    def incoming_update(self) -> Model:
        """Incoming update."""
        return self.pair_incoming_update[1]


class WebhookInfo(Model, kw_only=True):
    """Object `WebhookInfo`, see the [documentation](https://core.telegram.org/bots/api#webhookinfo).

    Describes the current status of a webhook.
    """

    url: str = field()
    """Webhook URL, may be empty if webhook is not set up."""

    has_custom_certificate: bool = field()
    """True, if a custom certificate was provided for webhook certificate checks."""

    pending_update_count: int = field()
    """Number of updates awaiting delivery."""

    ip_address: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Currently used webhook IP address."""

    last_error_date: Option[datetime] = field(default=..., converter=From[datetime | int | None])
    """Optional. Unix time for the most recent error that happened when trying
    to deliver an update via webhook."""

    last_error_message: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Error message in human-readable format for the most recent error
    that happened when trying to deliver an update via webhook."""

    last_synchronization_error_date: Option[datetime] = field(default=..., converter=From[datetime | int | None])
    """Optional. Unix time of the most recent error that happened when trying to
    synchronize available updates with Telegram datacenters."""

    max_connections: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The maximum allowed number of simultaneous HTTPS connections
    to the webhook for update delivery."""

    allowed_updates: Option[list[UpdateType]] = field(default=..., converter=From[list[UpdateType] | None])
    """Optional. A list of update types the bot is subscribed to. Defaults to all
    update types except chat_member, message_reaction, and message_reaction_count."""


class BotFullInfo(Model, kw_only=True):
    """Object `BotFullInfo`, see the [documentation](https://core.telegram.org/bots/api#botfullinfo).

    This object contains full information about the bot itself.
    """

    id: int = field()
    """Unique identifier for this bot. This number may have more than 32 significant
    bits and some programming languages may have difficulty/silent defects
    in interpreting it. But it has at most 52 significant bits, so a 64-bit integer
    or double-precision float type are safe for storing this identifier."""

    first_name: str = field()
    """Bot's first name."""

    can_join_groups: bool = field()
    """True, if the bot can be added to groups."""

    can_read_all_group_messages: bool = field()
    """True, if privacy mode is disabled for the bot."""

    supports_guest_queries: bool = field()
    """True, if the bot supports guest queries from chats it is not a member of."""

    supports_inline_queries: bool = field()
    """True, if the bot supports inline queries."""

    needs_inline_query_location: bool = field()
    """True, if the bot requests the location of the user with every inline query."""

    can_connect_to_business: bool = field()
    """True, if the bot can be connected to a user account to manage it."""

    has_main_web_app: bool = field()
    """True, if the bot has a main Web App."""

    has_topics_enabled: bool = field()
    """True, if the bot has forum topic mode enabled in private chats."""

    allows_users_to_create_topics: bool = field()
    """True, if the bot allows users to create and delete topics in private chats."""

    has_topic_sidebar: bool = field()
    """True, if topics in private chats with the bot are shown in a sidebar."""

    can_manage_bots: bool = field()
    """True, if other bots can be created to be controlled by the bot."""

    supports_join_request_queries: bool = field()
    """True, if the bot supports join request queries and can be assigned to process
    them."""

    is_bot: Literal[True] = field(default=True)
    """Always True."""

    username: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Bot's username."""

    active_usernames: Option[list[str]] = field(default=..., converter=From[list[str] | None])
    """Optional. If non-empty, the list of all active usernames of the bot."""

    inline_query_placeholder: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Placeholder for inline queries, which is shown in the input field
    after the bot's username; omitted if the default placeholder is used."""

    @magic_property
    def name(self) -> str:
        """Alias for bot's first name."""
        return self.first_name


class User(Model, kw_only=True):
    """Object `User`, see the [documentation](https://core.telegram.org/bots/api#user).

    This object represents a Telegram user or bot.
    """

    id: int = field()
    """Unique identifier for this user or bot. This number may have more than 32
    significant bits and some programming languages may have difficulty/silent
    defects in interpreting it. But it has at most 52 significant bits, so a 64-bit
    integer or double-precision float type are safe for storing this identifier."""

    is_bot: bool = field()
    """True, if this user is a bot."""

    first_name: str = field()
    """User's or bot's first name."""

    last_name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. User's or bot's last name."""

    username: Option[str] = field(default=..., converter=From[str | None])
    """Optional. User's or bot's username."""

    language_code: Option[str] = field(default=..., converter=From[str | None])
    """Optional. IETF language tag of the user's language."""

    is_premium: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if this user is a Telegram Premium user."""

    added_to_attachment_menu: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if this user added the bot to the attachment menu."""

    def __eq__(self, other: object, /) -> bool:
        if not isinstance(other, self.__class__):
            return NotImplemented
        return self.id == other.id

    @magic_property
    def default_accent_color(self) -> DefaultAccentColor:
        """User's or bot's accent color (non-premium)."""
        return DefaultAccentColor(self.id % len(DefaultAccentColor))

    @magic_property
    def full_name(self) -> str:
        """User's or bot's full name (`first_name` + `last_name`)."""
        return self.first_name + self.last_name.map(" ".__add__).unwrap_or("")


class Chat(Model, kw_only=True):
    """Object `Chat`, see the [documentation](https://core.telegram.org/bots/api#chat).

    This object represents a chat.
    """

    id: int = field()
    """Unique identifier for this chat. This number may have more than 32 significant
    bits and some programming languages may have difficulty/silent defects
    in interpreting it. But it has at most 52 significant bits, so a signed 64-bit
    integer or double-precision float type are safe for storing this identifier."""

    type: ChatType = field()
    """Type of the chat, can be either `private`, `group`, `supergroup` or `channel`."""

    title: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Title, for supergroups, channels and group chats."""

    username: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Username, for private chats, supergroups and channels if available."""

    first_name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. First name of the other party in a private chat."""

    last_name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Last name of the other party in a private chat."""

    is_forum: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the supergroup chat is a forum (has topics enabled)."""

    is_direct_messages: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the chat is the direct messages chat of a channel."""

    def __eq__(self, other: object, /) -> bool:
        if not isinstance(other, self.__class__):
            return NotImplemented
        return self.id == other.id

    @magic_property
    def full_name(self) -> Option[str]:
        """Optional. Full name (`first_name` + `last_name`) of the
        other party in a `private` chat.
        """
        return self.first_name.map(lambda x: x + " " + self.last_name.unwrap_or(""))


class ChatFullInfo(Model, kw_only=True):
    """Object `ChatFullInfo`, see the [documentation](https://core.telegram.org/bots/api#chatfullinfo).

    This object contains full information about a chat.
    """

    id: int = field()
    """Unique identifier for this chat. This number may have more than 32 significant
    bits and some programming languages may have difficulty/silent defects
    in interpreting it. But it has at most 52 significant bits, so a signed 64-bit
    integer or double-precision float type are safe for storing this identifier."""

    type: ChatType = field()
    """Type of the chat, can be either `private`, `group`, `supergroup` or `channel`."""

    accent_color_id: int = field()
    """Identifier of the accent color for the chat name and backgrounds of the chat
    photo, reply header, and link preview. See accent colors for more details."""

    max_reaction_count: int = field()
    """The maximum number of reactions that can be set on a message in the chat."""

    accepted_gift_types: AcceptedGiftTypes = field()
    """Information about types of gifts that are accepted by the chat or by the corresponding
    user for private chats."""

    title: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Title, for supergroups, channels and group chats."""

    username: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Username, for private chats, supergroups and channels if available."""

    first_name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. First name of the other party in a private chat."""

    last_name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Last name of the other party in a private chat."""

    is_forum: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the supergroup chat is a forum (has topics enabled)."""

    is_direct_messages: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the chat is the direct messages chat of a channel."""

    photo: Option[ChatPhoto] = field(default=..., converter=From["ChatPhoto | None"])
    """Optional. Chat photo."""

    active_usernames: Option[list[str]] = field(default=..., converter=From[list[str] | None])
    """Optional. If non-empty, the list of all active chat usernames; for private
    chats, supergroups and channels."""

    birthdate: Option[Birthdate] = field(default=..., converter=From["Birthdate | None"])
    """Optional. For private chats, the date of birth of the user."""

    business_intro: Option[BusinessIntro] = field(default=..., converter=From["BusinessIntro | None"])
    """Optional. For private chats with business accounts, the intro of the business."""

    business_location: Option[BusinessLocation] = field(default=..., converter=From["BusinessLocation | None"])
    """Optional. For private chats with business accounts, the location of the
    business."""

    business_opening_hours: Option[BusinessOpeningHours] = field(
        default=..., converter=From["BusinessOpeningHours | None"]
    )
    """Optional. For private chats with business accounts, the opening hours
    of the business."""

    personal_chat: Option[Chat] = field(default=..., converter=From["Chat | None"])
    """Optional. For private chats, the personal channel of the user."""

    parent_chat: Option[Chat] = field(default=..., converter=From["Chat | None"])
    """Optional. Information about the corresponding channel chat; for direct
    messages chats only."""

    available_reactions: Option[list[TypeAliases.Reaction]] = field(
        default=..., converter=From[list["ReactionTypeEmoji | ReactionTypeCustomEmoji | ReactionTypePaid"] | None]
    )
    """Optional. List of available reactions allowed in the chat. If omitted,
    then all emoji reactions are allowed."""

    background_custom_emoji_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Custom emoji identifier of the emoji chosen by the chat for the
    reply header and link preview background."""

    profile_accent_color_id: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Identifier of the accent color for the chat's profile background.
    See profile accent colors for more details."""

    profile_background_custom_emoji_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Custom emoji identifier of the emoji chosen by the chat for its
    profile background."""

    emoji_status_custom_emoji_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Custom emoji identifier of the emoji status of the chat or the
    other party in a private chat."""

    emoji_status_expiration_date: Option[datetime] = field(default=..., converter=From[datetime | int | None])
    """Optional. Expiration date of the emoji status of the chat or the other party
    in a private chat, in Unix time, if any."""

    bio: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Bio of the other party in a private chat."""

    has_private_forwards: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if privacy settings of the other party in the private chat
    allows to use tg://user?id=<user_id> links only in chats with the user."""

    has_restricted_voice_and_video_messages: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the privacy settings of the other party restrict sending
    voice and video note messages in the private chat."""

    join_to_send_messages: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if users need to join the supergroup before they can send
    messages."""

    join_by_request: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if all users directly joining the supergroup without using
    an invite link need to be approved by supergroup administrators."""

    description: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Description, for groups, supergroups and channel chats."""

    invite_link: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Primary invite link, for groups, supergroups and channel chats."""

    pinned_message: Option[Message] = field(default=..., converter=From["Message | None"])
    """Optional. The most recent pinned message (by sending date)."""

    permissions: Option[ChatPermissions] = field(default=..., converter=From["ChatPermissions | None"])
    """Optional. Default chat member permissions, for groups and supergroups."""

    can_send_paid_media: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if paid media messages can be sent or forwarded to the channel
    chat. The field is available only for channel chats."""

    slow_mode_delay: Option[int] = field(default=..., converter=From[int | None])
    """Optional. For supergroups, the minimum allowed delay between consecutive
    messages sent by each unprivileged user; in seconds."""

    unrestrict_boost_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. For supergroups, the minimum number of boosts that a non-administrator
    user needs to add in order to ignore slow mode and chat permissions."""

    message_auto_delete_time: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The time after which all messages sent to the chat will be automatically
    deleted; in seconds."""

    has_aggressive_anti_spam_enabled: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if aggressive anti-spam checks are enabled in the supergroup.
    The field is only available to chat administrators."""

    has_hidden_members: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if non-administrators can only get the list of bots and
    administrators in the chat."""

    has_protected_content: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if messages from the chat can't be forwarded to other chats."""

    has_visible_history: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if new chat members will have access to old messages; available
    only to chat administrators."""

    sticker_set_name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. For supergroups, name of the group sticker set."""

    can_set_sticker_set: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the bot can change the group sticker set."""

    custom_emoji_sticker_set_name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. For supergroups, the name of the group's custom emoji sticker
    set. Custom emoji from this set can be used by all users and bots in the group."""

    linked_chat_id: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Unique identifier for the linked chat, i.e. the discussion group
    identifier for a channel and vice versa; for supergroups and channel chats.
    This identifier may be greater than 32 bits and some programming languages
    may have difficulty/silent defects in interpreting it. But it is smaller
    than 52 bits, so a signed 64 bit integer or double-precision float type are
    safe for storing this identifier."""

    location: Option[ChatLocation] = field(default=..., converter=From["ChatLocation | None"])
    """Optional. For supergroups, the location to which the supergroup is connected."""

    rating: Option[UserRating] = field(default=..., converter=From["UserRating | None"])
    """Optional. For private chats, the rating of the user if any."""

    first_profile_audio: Option[Audio] = field(default=..., converter=From["Audio | None"])
    """Optional. For private chats, the first audio added to the profile of the
    user."""

    unique_gift_colors: Option[UniqueGiftColors] = field(default=..., converter=From["UniqueGiftColors | None"])
    """Optional. The color scheme based on a unique gift that must be used for the
    chat's name, message replies and link previews."""

    paid_message_star_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The number of Telegram Stars a general user has to pay to send a
    message to the chat."""

    guard_bot: Option[User] = field(default=..., converter=From["User | None"])
    """Optional. The bot that processes join request queries in the chat. The field
    is only available to chat administrators."""

    community: Option[Community] = field(default=..., converter=From["Community | None"])
    """Optional. The Community to which the chat belongs."""

    ton_wallet_card: Option[TonWalletCard] = field(default=..., converter=From["TonWalletCard | None"])
    """Optional. For private chats, the TON wallet card of the user, which is shown
    on their profile page."""

    share_theme: Option[Sum[ChatShareThemeEmoji, ChatShareThemeUniqueGift]] = field(
        default=..., converter=From["ChatShareThemeEmoji | ChatShareThemeUniqueGift | None"]
    )
    """Optional. For private chats, supergroups and channels, the theme of the
    screen for sharing a link to the user or the chat; omitted if the default theme
    is used."""


class Message(MaybeInaccessibleMessage, kw_only=True):
    """Object `Message`, see the [documentation](https://core.telegram.org/bots/api#message).

    This object represents a message.
    """

    message_id: int = field()
    """Unique message identifier inside this chat; 0 for ephemeral messages.
    In specific instances (e.g., a message containing a video sent to a big chat),
    the server might automatically schedule a message instead of sending it
    immediately. In such cases, this field will be 0 and the relevant message
    will be unusable until it is actually sent."""

    date: datetime = field(converter=From[datetime | int])
    """Date the message was sent in Unix time. It is always a positive number, representing
    a valid date."""

    chat: Chat = field()
    """Chat the message belongs to."""

    message_thread_id: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Unique identifier of a message thread or forum topic to which
    the message belongs; for supergroups and private chats only."""

    direct_messages_topic: Option[DirectMessagesTopic] = field(
        default=..., converter=From["DirectMessagesTopic | None"]
    )
    """Optional. Information about the direct messages chat topic that contains
    the message."""

    from_: Option[User] = field(default=..., converter=From["User | None"])
    """Optional. Sender of the message; may be empty for messages sent to channels.
    For backward compatibility, if the message was sent on behalf of a chat,
    the field contains a fake sender user in non-channel chats."""

    sender_chat: Option[Chat] = field(default=..., converter=From["Chat | None"])
    """Optional. Sender of the message when sent on behalf of a chat. For example,
    the supergroup itself for messages sent by its anonymous administrators
    or a linked channel for messages automatically forwarded to the channel's
    discussion group. For backward compatibility, if the message was sent
    on behalf of a chat, the field from contains a fake sender user in non-channel
    chats."""

    sender_boost_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. If the sender of the message boosted the chat, the number of boosts
    added by the user."""

    sender_business_bot: Option[User] = field(default=..., converter=From["User | None"])
    """Optional. The bot that actually sent the message on behalf of the business
    account. Available only for outgoing messages sent on behalf of the connected
    business account."""

    sender_tag: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Tag or custom title of the sender of the message; for supergroups
    only."""

    receiver_user: Option[User] = field(default=..., converter=From["User | None"])
    """Optional. For ephemeral messages, the user who received the message."""

    ephemeral_message_id: Option[int] = field(default=..., converter=From[int | None])
    """Optional. For ephemeral messages, identifier of the ephemeral message
    inside this chat. The identifier may be reused for another ephemeral message
    after the message is deleted or expires."""

    guest_query_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. The unique identifier for the guest query. Use this identifier
    with the method answerGuestQuery to send a response message. If non-empty,
    the message belongs to the chat where the guest bot was summoned, which may
    not coincide with other existing bot chats sharing the same identifier."""

    business_connection_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Unique identifier of the business connection from which the
    message was received. If non-empty, the message belongs to a chat of the
    corresponding business account that is independent from any potential
    bot chat which might share the same identifier."""

    forward_origin: Option[Sum[MessageOriginUser, MessageOriginHiddenUser, MessageOriginChat, MessageOriginChannel]] = (
        field(
            default=...,
            converter=From[
                "MessageOriginUser | MessageOriginHiddenUser | MessageOriginChat | MessageOriginChannel | None"
            ],
        )
    )
    """Optional. Information about the original message for forwarded messages."""

    is_topic_message: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the message is sent to a topic in a forum supergroup or
    a private chat with the bot."""

    is_automatic_forward: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the message is a channel post that was automatically
    forwarded to the connected discussion group."""

    reply_to_message: Option[Message] = field(default=..., converter=From["Message | None"])
    """Optional. For replies in the same chat and message thread, the original
    message. Note that the Message object in this field will not contain further
    reply_to_message fields even if it itself is a reply. If the message is a
    reply to an ephemeral message, then this field may be omitted."""

    external_reply: Option[ExternalReplyInfo] = field(default=..., converter=From["ExternalReplyInfo | None"])
    """Optional. Information about the message that is being replied to, which
    may come from another chat or forum topic."""

    quote: Option[TextQuote] = field(default=..., converter=From["TextQuote | None"])
    """Optional. For replies that quote part of the original message, the quoted
    part of the message."""

    reply_to_story: Option[Story] = field(default=..., converter=From["Story | None"])
    """Optional. For replies to a story, the original story."""

    reply_to_checklist_task_id: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Identifier of the specific checklist task that is being replied
    to."""

    reply_to_poll_option_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Persistent identifier of the specific poll option that is being
    replied to."""

    via_bot: Option[User] = field(default=..., converter=From["User | None"])
    """Optional. Bot through which the message was sent."""

    guest_bot_caller_user: Option[User] = field(default=..., converter=From["User | None"])
    """Optional. For a message sent by a guest bot, this is the user whose original
    message triggered the bot's response."""

    guest_bot_caller_chat: Option[Chat] = field(default=..., converter=From["Chat | None"])
    """Optional. For a message sent by a guest bot, this is the chat whose original
    message triggered the bot's response."""

    edit_date: Option[datetime] = field(default=..., converter=From[datetime | int | None])
    """Optional. Date the message was last edited in Unix time."""

    has_protected_content: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the message can't be forwarded."""

    is_from_offline: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the message was sent by an implicit action, for example,
    as an away or a greeting business message, or as a scheduled message."""

    is_paid_post: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the message is a paid post. Note that such posts must not
    be deleted for 24 hours to receive the payment and can't be edited."""

    media_group_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. The unique identifier inside this chat of a media message group
    this message belongs to."""

    author_signature: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Signature of the post author for messages in channels, or the
    custom title of an anonymous group administrator."""

    paid_star_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The number of Telegram Stars that were paid by the sender of the
    message to send it."""

    text: Option[str] = field(default=..., converter=From[str | None])
    """Optional. For text messages, the actual UTF-8 text of the message."""

    entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. For text messages, special entities like usernames, URLs, bot
    commands, etc. that appear in the text."""

    link_preview_options: Option[LinkPreviewOptions] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("link_preview_options"),
            default=UNSET,
        ),
        converter=From["LinkPreviewOptions | None"],
    )
    """Optional. Options used for link preview generation for the message, if
    it is a text message and link preview options were changed."""

    suggested_post_info: Option[SuggestedPostInfo] = field(default=..., converter=From["SuggestedPostInfo | None"])
    """Optional. Information about suggested post parameters if the message
    is a suggested post in a channel direct messages chat. If the message is an
    approved or declined suggested post, then it can't be edited."""

    effect_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Unique identifier of the message effect added to the message."""

    rich_message: Option[RichMessage] = field(default=..., converter=From["RichMessage | None"])
    """Optional. Message is a rich formatted message."""

    animation: Option[Animation] = field(default=..., converter=From["Animation | None"])
    """Optional. Message is an animation, information about the animation. For
    backward compatibility, when this field is set, the document field will
    also be set."""

    audio: Option[Audio] = field(default=..., converter=From["Audio | None"])
    """Optional. Message is an audio file, information about the file."""

    document: Option[Document] = field(default=..., converter=From["Document | None"])
    """Optional. Message is a general file, information about the file."""

    live_photo: Option[LivePhoto] = field(default=..., converter=From["LivePhoto | None"])
    """Optional. Message is a live photo, information about the live photo. For
    backward compatibility, when this field is set, the photo field will also
    be set."""

    paid_media: Option[PaidMediaInfo] = field(default=..., converter=From["PaidMediaInfo | None"])
    """Optional. Message contains paid media; information about the paid media."""

    photo: Option[list[PhotoSize]] = field(default=..., converter=From[list["PhotoSize"] | None])
    """Optional. Message is a photo, available sizes of the photo."""

    sticker: Option[Sticker] = field(default=..., converter=From["Sticker | None"])
    """Optional. Message is a sticker, information about the sticker."""

    story: Option[Story] = field(default=..., converter=From["Story | None"])
    """Optional. Message is a forwarded story."""

    video: Option[Video] = field(default=..., converter=From["Video | None"])
    """Optional. Message is a video, information about the video."""

    video_note: Option[VideoNote] = field(default=..., converter=From["VideoNote | None"])
    """Optional. Message is a video note, information about the video message."""

    voice: Option[Voice] = field(default=..., converter=From["Voice | None"])
    """Optional. Message is a voice message, information about the file."""

    widget: Option[Widget] = field(default=..., converter=From["Widget | None"])
    """Optional. Message is an HTML widget, information about the widget."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Caption for the animation, audio, document, live photo, paid
    media, photo, video, voice, or widget."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. For messages with a caption, special entities like usernames,
    URLs, bot commands, etc. that appear in the caption."""

    show_caption_above_media: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the caption must be shown above the message media or the
    widget."""

    has_media_spoiler: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the message media is covered by a spoiler animation."""

    checklist: Option[Checklist] = field(default=..., converter=From["Checklist | None"])
    """Optional. Message is a checklist."""

    contact: Option[Contact] = field(default=..., converter=From["Contact | None"])
    """Optional. Message is a shared contact, information about the contact."""

    dice: Option[Dice] = field(default=..., converter=From["Dice | None"])
    """Optional. Message is a dice with random value."""

    game: Option[Game] = field(default=..., converter=From["Game | None"])
    """Optional. Message is a game, information about the game. More about games:
    https://core.telegram.org/bots/api#games."""

    poll: Option[Poll] = field(default=..., converter=From["Poll | None"])
    """Optional. Message is a native poll, information about the poll."""

    venue: Option[Venue] = field(default=..., converter=From["Venue | None"])
    """Optional. Message is a venue, information about the venue. For backward
    compatibility, when this field is set, the location field will also be set."""

    location: Option[Location] = field(default=..., converter=From["Location | None"])
    """Optional. Message is a shared location, information about the location."""

    new_chat_members: Option[list[User]] = field(default=..., converter=From[list["User"] | None])
    """Optional. New members that were added to the group or supergroup and information
    about them (the bot itself may be one of these members)."""

    left_chat_member: Option[User] = field(default=..., converter=From["User | None"])
    """Optional. A member was removed from the group, information about them (this
    member may be the bot itself)."""

    chat_owner_left: Option[ChatOwnerLeft] = field(default=..., converter=From["ChatOwnerLeft | None"])
    """Optional. Service message: chat owner has left."""

    chat_owner_changed: Option[ChatOwnerChanged] = field(default=..., converter=From["ChatOwnerChanged | None"])
    """Optional. Service message: chat owner has changed."""

    new_chat_title: Option[str] = field(default=..., converter=From[str | None])
    """Optional. A chat title was changed to this value."""

    new_chat_photo: Option[list[PhotoSize]] = field(default=..., converter=From[list["PhotoSize"] | None])
    """Optional. A chat photo was change to this value."""

    delete_chat_photo: Option[Literal[True]] = field(default=..., converter=From[Literal[True] | None])
    """Optional. Service message: the chat photo was deleted."""

    group_chat_created: Option[Literal[True]] = field(default=..., converter=From[Literal[True] | None])
    """Optional. Service message: the group has been created."""

    supergroup_chat_created: Option[Literal[True]] = field(default=..., converter=From[Literal[True] | None])
    """Optional. Service message: the supergroup has been created. This field
    can't be received in a message coming through updates, because bot can't
    be a member of a supergroup when it is created. It can only be found in reply_to_message
    if someone replies to a very first message in a directly created supergroup."""

    channel_chat_created: Option[Literal[True]] = field(default=..., converter=From[Literal[True] | None])
    """Optional. Service message: the channel has been created. This field can't
    be received in a message coming through updates, because bot can't be a member
    of a channel when it is created. It can only be found in reply_to_message
    if someone replies to a very first message in a channel."""

    message_auto_delete_timer_changed: Option[MessageAutoDeleteTimerChanged] = field(
        default=..., converter=From["MessageAutoDeleteTimerChanged | None"]
    )
    """Optional. Service message: auto-delete timer settings changed in the
    chat."""

    migrate_to_chat_id: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The group has been migrated to a supergroup with the specified
    identifier. This number may have more than 32 significant bits and some
    programming languages may have difficulty/silent defects in interpreting
    it. But it has at most 52 significant bits, so a signed 64-bit integer or double-precision
    float type are safe for storing this identifier."""

    migrate_from_chat_id: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The supergroup has been migrated from a group with the specified
    identifier. This number may have more than 32 significant bits and some
    programming languages may have difficulty/silent defects in interpreting
    it. But it has at most 52 significant bits, so a signed 64-bit integer or double-precision
    float type are safe for storing this identifier."""

    pinned_message: Option[TypeAliases.AccessibleMessage] = field(
        default=..., converter=From["Message | InaccessibleMessage | None"]
    )
    """Optional. Specified message was pinned. Note that the Message object in
    this field will not contain further reply_to_message fields even if it
    itself is a reply."""

    invoice: Option[Invoice] = field(default=..., converter=From["Invoice | None"])
    """Optional. Message is an invoice for a payment, information about the invoice.
    More about payments: https://core.telegram.org/bots/api#payments."""

    successful_payment: Option[SuccessfulPayment] = field(default=..., converter=From["SuccessfulPayment | None"])
    """Optional. Message is a service message about a successful payment, information
    about the payment. More about payments: https://core.telegram.org/bots/api#payments."""

    refunded_payment: Option[RefundedPayment] = field(default=..., converter=From["RefundedPayment | None"])
    """Optional. Message is a service message about a refunded payment, information
    about the payment. More about payments: https://core.telegram.org/bots/api#payments."""

    users_shared: Option[UsersShared] = field(default=..., converter=From["UsersShared | None"])
    """Optional. Service message: users were shared with the bot."""

    chat_shared: Option[ChatShared] = field(default=..., converter=From["ChatShared | None"])
    """Optional. Service message: a chat was shared with the bot."""

    gift: Option[GiftInfo] = field(default=..., converter=From["GiftInfo | None"])
    """Optional. Service message: a regular gift was sent or received."""

    unique_gift: Option[UniqueGiftInfo] = field(default=..., converter=From["UniqueGiftInfo | None"])
    """Optional. Service message: a unique gift was sent or received."""

    gift_upgrade_sent: Option[GiftInfo] = field(default=..., converter=From["GiftInfo | None"])
    """Optional. Service message: upgrade of a gift was purchased after the gift
    was sent."""

    connected_website: Option[str] = field(default=..., converter=From[str | None])
    """Optional. The domain name of the website on which the user has logged in.
    More about Telegram Login: https://core.telegram.org/widgets/login."""

    write_access_allowed: Option[WriteAccessAllowed] = field(default=..., converter=From["WriteAccessAllowed | None"])
    """Optional. Service message: the user allowed the bot to write messages after
    adding it to the attachment or side menu, launching a Web App from a link,
    or accepting an explicit request from a Web App sent by the method requestWriteAccess,
    or the user was invited to the private chat with the bot by the owner of the
    bot."""

    passport_data: Option[PassportData] = field(default=..., converter=From["PassportData | None"])
    """Optional. Telegram Passport data."""

    proximity_alert_triggered: Option[ProximityAlertTriggered] = field(
        default=..., converter=From["ProximityAlertTriggered | None"]
    )
    """Optional. Service message: a user in the chat triggered another user's
    proximity alert while sharing Live Location."""

    boost_added: Option[ChatBoostAdded] = field(default=..., converter=From["ChatBoostAdded | None"])
    """Optional. Service message: user boosted the chat."""

    chat_background_set: Option[ChatBackground] = field(default=..., converter=From["ChatBackground | None"])
    """Optional. Service message: chat background set."""

    checklist_tasks_done: Option[ChecklistTasksDone] = field(default=..., converter=From["ChecklistTasksDone | None"])
    """Optional. Service message: some tasks in a checklist were marked as done
    or not done."""

    checklist_tasks_added: Option[ChecklistTasksAdded] = field(
        default=..., converter=From["ChecklistTasksAdded | None"]
    )
    """Optional. Service message: tasks were added to a checklist."""

    community_chat_added: Option[CommunityChatAdded] = field(default=..., converter=From["CommunityChatAdded | None"])
    """Optional. Service message: chat or bot added to a Community."""

    community_chat_joined: Option[CommunityChatJoined] = field(
        default=..., converter=From["CommunityChatJoined | None"]
    )
    """Optional. Service message: chat was joined by a user from a Community."""

    community_chat_removed: Option[CommunityChatRemoved] = field(
        default=..., converter=From["CommunityChatRemoved | None"]
    )
    """Optional. Service message: chat or bot removed from a Community."""

    direct_message_price_changed: Option[DirectMessagePriceChanged] = field(
        default=..., converter=From["DirectMessagePriceChanged | None"]
    )
    """Optional. Service message: the price for paid messages in the corresponding
    direct messages chat of a channel has changed."""

    forum_topic_created: Option[ForumTopicCreated] = field(default=..., converter=From["ForumTopicCreated | None"])
    """Optional. Service message: forum topic created."""

    forum_topic_edited: Option[ForumTopicEdited] = field(default=..., converter=From["ForumTopicEdited | None"])
    """Optional. Service message: forum topic edited."""

    forum_topic_closed: Option[ForumTopicClosed] = field(default=..., converter=From["ForumTopicClosed | None"])
    """Optional. Service message: forum topic closed."""

    forum_topic_reopened: Option[ForumTopicReopened] = field(default=..., converter=From["ForumTopicReopened | None"])
    """Optional. Service message: forum topic reopened."""

    general_forum_topic_hidden: Option[GeneralForumTopicHidden] = field(
        default=..., converter=From["GeneralForumTopicHidden | None"]
    )
    """Optional. Service message: the 'General' forum topic hidden."""

    general_forum_topic_unhidden: Option[GeneralForumTopicUnhidden] = field(
        default=..., converter=From["GeneralForumTopicUnhidden | None"]
    )
    """Optional. Service message: the 'General' forum topic unhidden."""

    giveaway_created: Option[GiveawayCreated] = field(default=..., converter=From["GiveawayCreated | None"])
    """Optional. Service message: a scheduled giveaway was created."""

    giveaway: Option[Giveaway] = field(default=..., converter=From["Giveaway | None"])
    """Optional. The message is a scheduled giveaway message."""

    giveaway_winners: Option[GiveawayWinners] = field(default=..., converter=From["GiveawayWinners | None"])
    """Optional. A giveaway with public winners was completed."""

    giveaway_completed: Option[GiveawayCompleted] = field(default=..., converter=From["GiveawayCompleted | None"])
    """Optional. Service message: a giveaway without public winners was completed."""

    managed_bot_created: Option[ManagedBotCreated] = field(default=..., converter=From["ManagedBotCreated | None"])
    """Optional. Service message: user created a bot that will be managed by the
    current bot."""

    paid_message_price_changed: Option[PaidMessagePriceChanged] = field(
        default=..., converter=From["PaidMessagePriceChanged | None"]
    )
    """Optional. Service message: the price for paid messages has changed in the
    chat."""

    paid_messages_waived: Option[PaidMessagesWaived] = field(default=..., converter=From["PaidMessagesWaived | None"])
    """Optional. Service message: the sender of the message used a link of the other
    user, which allows sending messages to the user without paying Telegram
    Stars."""

    poll_option_added: Option[PollOptionAdded] = field(default=..., converter=From["PollOptionAdded | None"])
    """Optional. Service message: answer option was added to a poll."""

    poll_option_deleted: Option[PollOptionDeleted] = field(default=..., converter=From["PollOptionDeleted | None"])
    """Optional. Service message: answer option was deleted from a poll."""

    suggested_post_approved: Option[SuggestedPostApproved] = field(
        default=..., converter=From["SuggestedPostApproved | None"]
    )
    """Optional. Service message: a suggested post was approved."""

    suggested_post_approval_failed: Option[SuggestedPostApprovalFailed] = field(
        default=..., converter=From["SuggestedPostApprovalFailed | None"]
    )
    """Optional. Service message: approval of a suggested post has failed."""

    suggested_post_declined: Option[SuggestedPostDeclined] = field(
        default=..., converter=From["SuggestedPostDeclined | None"]
    )
    """Optional. Service message: a suggested post was declined."""

    suggested_post_paid: Option[SuggestedPostPaid] = field(default=..., converter=From["SuggestedPostPaid | None"])
    """Optional. Service message: payment for a suggested post was received."""

    suggested_post_refunded: Option[SuggestedPostRefunded] = field(
        default=..., converter=From["SuggestedPostRefunded | None"]
    )
    """Optional. Service message: payment for a suggested post was refunded."""

    ton_wallet_transfer: Option[TonWalletTransfer] = field(default=..., converter=From["TonWalletTransfer | None"])
    """Optional. Service message: a transfer with a TON wallet."""

    video_chat_scheduled: Option[VideoChatScheduled] = field(default=..., converter=From["VideoChatScheduled | None"])
    """Optional. Service message: video chat scheduled."""

    video_chat_started: Option[VideoChatStarted] = field(default=..., converter=From["VideoChatStarted | None"])
    """Optional. Service message: video chat started."""

    video_chat_ended: Option[VideoChatEnded] = field(default=..., converter=From["VideoChatEnded | None"])
    """Optional. Service message: video chat ended."""

    video_chat_participants_invited: Option[VideoChatParticipantsInvited] = field(
        default=..., converter=From["VideoChatParticipantsInvited | None"]
    )
    """Optional. Service message: new participants invited to a video chat."""

    web_app_data: Option[WebAppData] = field(default=..., converter=From["WebAppData | None"])
    """Optional. Service message: data sent by a Web App."""

    reply_markup: Option[InlineKeyboardMarkup] = field(default=..., converter=From["InlineKeyboardMarkup | None"])
    """Optional. Inline keyboard attached to the message. login_url buttons
    are represented as ordinary url buttons."""

    def __eq__(self, other: object, /) -> bool:
        if not isinstance(other, self.__class__):
            return NotImplemented
        return self.message_id == other.message_id and self.chat_id == other.chat_id

    @magic_cached_property
    def content_type(self) -> ContentType:
        """Type of content that the message contains."""
        for content in ContentType:
            if not is_none(getattr(self, content.value, None)):
                return content

        return ContentType.UNKNOWN

    @magic_property
    def from_user(self) -> "User":
        """`from_user` instead of `from_.unwrap()`."""
        return self.from_.unwrap()

    @magic_property
    def chat_id(self) -> int:
        """`chat_id` instead of `chat.id`."""
        return self.chat.id

    @magic_property
    def chat_title(self) -> str:
        """Chat title, for `supergroups`, `channels` and `group` chats.
        Full name, for `private` chat.
        """
        return self.chat.full_name.unwrap() if self.chat.type == ChatType.PRIVATE else self.chat.title.unwrap()


class MessageId(Model, kw_only=True):
    """Object `MessageId`, see the [documentation](https://core.telegram.org/bots/api#messageid).

    This object represents a unique message identifier.
    """

    message_id: int = field()
    """Unique message identifier. In specific instances (e.g., message containing
    a video sent to a big chat), the server might automatically schedule a message
    instead of sending it immediately. In such cases, this field will be 0 and
    the relevant message will be unusable until it is actually sent."""


class InaccessibleMessage(MaybeInaccessibleMessage, kw_only=True):
    """Object `InaccessibleMessage`, see the [documentation](https://core.telegram.org/bots/api#inaccessiblemessage).

    This object describes a message that was deleted or is otherwise inaccessible to the bot.
    """

    chat: Chat = field()
    """Chat the message belonged to."""

    message_id: int = field()
    """Unique message identifier inside the chat."""

    date: Literal[0] = field(default=0)
    """Always 0. The field can be used to differentiate regular and inaccessible
    messages."""


class MessageEntity(Model, kw_only=True):
    """Object `MessageEntity`, see the [documentation](https://core.telegram.org/bots/api#messageentity).

    This object represents one special entity in a text message. For example, hashtags, usernames, URLs, etc.
    """

    type: MessageEntityType = field()
    """Type of the entity. Currently, can be `mention` (@username), `hashtag`
    (#hashtag or #hashtag@chatusername), `cashtag` ($USD or $USD@chatusername),
    `bot_command` (/start@jobs_bot), `url` (https://telegram.org), `email`
    (do-not-reply@telegram.org), `phone_number` (+1-212-555-0123),
    `bank_card_number` (bank card number), `ton_address` (address in the
    TON blockchain), `bold` (bold text), `italic` (italic text), `underline`
    (underlined text), `strikethrough` (strikethrough text), `spoiler`
    (spoiler message), `blockquote` (block quotation), `expandable_blockquote`
    (collapsed-by-default block quotation), `code` (monowidth string),
    `pre` (monowidth block), `text_link` (for clickable text URLs), `text_mention`
    (for users without usernames), `custom_emoji` (for inline custom emoji
    stickers), or `date_time` (for formatted date and time)."""

    offset: int = field()
    """Offset in UTF-16 code units to the start of the entity."""

    length: int = field()
    """Length of the entity in UTF-16 code units."""

    url: Option[str] = field(default=..., converter=From[str | None])
    """Optional. For `text_link` only, URL that will be opened after user taps
    on the text."""

    user: Option[User] = field(default=..., converter=From["User | None"])
    """Optional. For `text_mention` only, the mentioned user."""

    language: Option[str] = field(default=..., converter=From[str | None])
    """Optional. For `pre` only, the programming language of the entity text."""

    custom_emoji_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. For `custom_emoji` only, unique identifier of the custom emoji.
    Use getCustomEmojiStickers to get full information about the sticker."""

    unix_time: Option[datetime] = field(default=..., converter=From[datetime | int | None])
    """Optional. For `date_time` only, the Unix time associated with the entity."""

    date_time_format: Option[DateTimeFormatSeq] = field(
        default=..., converter=From[typing.Iterable[str | DateTimeFormat] | None]
    )
    """Optional. For `date_time` only, the string that defines the formatting
    of the date and time. See date-time entity formatting for more details."""


class TextQuote(Model, kw_only=True):
    """Object `TextQuote`, see the [documentation](https://core.telegram.org/bots/api#textquote).

    This object contains information about the quoted part of a message that is replied to by the given message.
    """

    text: str = field()
    """Text of the quoted part of a message that is replied to by the given message;
    may be empty if the quote was chosen from a rich message."""

    position: int = field()
    """Approximate quote position in the original message in UTF-16 code units
    as specified by the sender. For quotes from rich messages, it is the position
    in the text formed by joining plain texts of all quotable texts of the message,
    separated by line feeds."""

    entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. Special entities that appear in the quote. Currently, only bold,
    italic, underline, strikethrough, spoiler, custom_emoji, and date_time
    entities are kept in quotes."""

    rich_texts: Option[TypeAliases.RichTexts] = field(
        default=...,
        converter=From[
            list[
                "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
            ]
            | None
        ],
    )
    """Optional. Rich text of the quote if it was chosen from a rich message. May
    contain only plain text, RichTextBold, RichTextItalic, RichTextUnderline,
    RichTextStrikethrough, RichTextSpoiler, RichTextSubscript, RichTextSuperscript,
    RichTextDateTime, RichTextCustomEmoji, RichTextMathematicalExpression,
    and arrays of them."""

    is_manual: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the quote was chosen manually by the message sender.
    Otherwise, the quote was added automatically by the server."""


class ExternalReplyInfo(Model, kw_only=True):
    """Object `ExternalReplyInfo`, see the [documentation](https://core.telegram.org/bots/api#externalreplyinfo).

    This object contains information about a message that is being replied to, which may come from another chat or forum topic.
    """

    origin: Sum[MessageOriginUser, MessageOriginHiddenUser, MessageOriginChat, MessageOriginChannel] = field(
        converter=From["MessageOriginUser | MessageOriginHiddenUser | MessageOriginChat | MessageOriginChannel"]
    )
    """Origin of the message replied to by the given message."""

    chat: Option[Chat] = field(default=..., converter=From["Chat | None"])
    """Optional. Chat the original message belongs to. Available only if the chat
    is a supergroup or a channel."""

    message_id: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Unique message identifier inside the original chat. Available
    only if the original chat is a supergroup or a channel."""

    link_preview_options: Option[LinkPreviewOptions] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("link_preview_options"),
            default=UNSET,
        ),
        converter=From["LinkPreviewOptions | None"],
    )
    """Optional. Options used for link preview generation for the original message,
    if it is a text message."""

    animation: Option[Animation] = field(default=..., converter=From["Animation | None"])
    """Optional. Message is an animation, information about the animation."""

    audio: Option[Audio] = field(default=..., converter=From["Audio | None"])
    """Optional. Message is an audio file, information about the file."""

    document: Option[Document] = field(default=..., converter=From["Document | None"])
    """Optional. Message is a general file, information about the file."""

    live_photo: Option[LivePhoto] = field(default=..., converter=From["LivePhoto | None"])
    """Optional. Message is a live photo, information about the live photo."""

    paid_media: Option[PaidMediaInfo] = field(default=..., converter=From["PaidMediaInfo | None"])
    """Optional. Message contains paid media; information about the paid media."""

    photo: Option[list[PhotoSize]] = field(default=..., converter=From[list["PhotoSize"] | None])
    """Optional. Message is a photo, available sizes of the photo."""

    sticker: Option[Sticker] = field(default=..., converter=From["Sticker | None"])
    """Optional. Message is a sticker, information about the sticker."""

    story: Option[Story] = field(default=..., converter=From["Story | None"])
    """Optional. Message is a forwarded story."""

    video: Option[Video] = field(default=..., converter=From["Video | None"])
    """Optional. Message is a video, information about the video."""

    video_note: Option[VideoNote] = field(default=..., converter=From["VideoNote | None"])
    """Optional. Message is a video note, information about the video message."""

    voice: Option[Voice] = field(default=..., converter=From["Voice | None"])
    """Optional. Message is a voice message, information about the file."""

    widget: Option[Widget] = field(default=..., converter=From["Widget | None"])
    """Optional. Message is an HTML widget, information about the widget."""

    has_media_spoiler: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the message media is covered by a spoiler animation."""

    checklist: Option[Checklist] = field(default=..., converter=From["Checklist | None"])
    """Optional. Message is a checklist."""

    contact: Option[Contact] = field(default=..., converter=From["Contact | None"])
    """Optional. Message is a shared contact, information about the contact."""

    dice: Option[Dice] = field(default=..., converter=From["Dice | None"])
    """Optional. Message is a dice with random value."""

    game: Option[Game] = field(default=..., converter=From["Game | None"])
    """Optional. Message is a game, information about the game. More about games:
    https://core.telegram.org/bots/api#games."""

    giveaway: Option[Giveaway] = field(default=..., converter=From["Giveaway | None"])
    """Optional. Message is a scheduled giveaway, information about the giveaway."""

    giveaway_winners: Option[GiveawayWinners] = field(default=..., converter=From["GiveawayWinners | None"])
    """Optional. A giveaway with public winners was completed."""

    invoice: Option[Invoice] = field(default=..., converter=From["Invoice | None"])
    """Optional. Message is an invoice for a payment, information about the invoice.
    More about payments: https://core.telegram.org/bots/api#payments."""

    location: Option[Location] = field(default=..., converter=From["Location | None"])
    """Optional. Message is a shared location, information about the location."""

    poll: Option[Poll] = field(default=..., converter=From["Poll | None"])
    """Optional. Message is a native poll, information about the poll."""

    venue: Option[Venue] = field(default=..., converter=From["Venue | None"])
    """Optional. Message is a venue, information about the venue."""


class ReplyParameters(Model, kw_only=True):
    """Object `ReplyParameters`, see the [documentation](https://core.telegram.org/bots/api#replyparameters).

    Describes reply parameters for the message that is being sent.
    """

    message_id: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Identifier of the message that will be replied to in the current
    chat, or in the chat chat_id if it is specified. Required if ephemeral_message_id
    isn't specified."""

    chat_id: Option[TypeAliases.ChatId] = field(default=..., converter=From[int | str | None])
    """Optional. If the message to be replied to is from a different chat, unique
    identifier for the chat or username of the bot, supergroup, or channel in
    the format @username. Not supported for messages sent on behalf of a business
    account, messages from channel direct messages chats and ephemeral messages."""

    ephemeral_message_id: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Identifier of the incoming ephemeral message that will be replied
    to in the current chat. A reply to an ephemeral message must itself be an ephemeral
    message. An ephemeral message may only be replied to within 15 seconds of
    being sent. Required if message_id isn't specified."""

    allow_sending_without_reply: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the message should be sent even if the specified message
    to be replied to is not found. Always False for replies in another chat or
    forum topic, and sent ephemeral messages. Always True for messages sent
    on behalf of a business account."""

    quote: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Quoted part of the message to be replied to; 0-1024 characters
    after entities parsing. The quote must be an exact substring of the message
    to be replied to, including bold, italic, underline, strikethrough, spoiler,
    custom_emoji, and date_time entities. The message will fail to send if
    the quote isn't found in the original message. Ignored for ephemeral messages."""

    quote_parse_mode: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Mode for parsing entities in the quote. See formatting options
    for more details."""

    quote_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. A JSON-serialized list of special entities that appear in the
    quote. It can be specified instead of quote_parse_mode."""

    quote_rich_texts: Option[TypeAliases.RichTexts] = field(
        default=...,
        converter=From[
            list[
                "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
            ]
            | None
        ],
    )
    """Optional. A JSON-serialized list of quoted parts of the rich message to
    be replied to. Must contain one element for each quoted text of the message
    in the order of their appearance. Each of the following is a separate quoted
    text: the text of a paragraph, a heading, a preformatted block, a footer,
    or a mathematical expression; the text and the credit of a block quotation
    or a pull quotation; the summary of a details block; the caption and each
    cell of a table; the text and the credit of a caption of a media block, a collage,
    a slideshow, or a map. Texts of blocks nested in lists, block quotations,
    details, collages, and slideshows are separate quoted texts too. The first
    and the last elements can contain only a part of the corresponding text;
    all other elements must contain the whole text. Formatting of the quoted
    parts must be kept, and rich texts must be nested in the same way as in the message
    received from the server. Mathematical expressions must be quoted entirely.
    Buttons in RichBlockButtons, anchors and dividers can't be quoted. Up
    to 32 quoted texts with total length up to 1024 characters can be specified.
    Only plain text, RichTextBold, RichTextItalic, RichTextUnderline,
    RichTextStrikethrough, RichTextSpoiler, RichTextSubscript, RichTextSuperscript,
    RichTextDateTime, RichTextCustomEmoji, RichTextMathematicalExpression,
    and arrays of them are kept in the quote; other rich text types are replaced
    with their text. If non-empty, then quote, quote_parse_mode and quote_entities
    are ignored."""

    quote_position: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Position of the quote in the original message in UTF-16 code units.
    For quotes from rich messages, it is the position in the text formed by joining
    plain texts of all quotable texts of the message, separated by line feeds."""

    checklist_task_id: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Identifier of the specific checklist task to be replied to."""

    poll_option_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Persistent identifier of the specific poll option to be replied
    to."""


class EphemeralMessageParameters(Model, kw_only=True):
    """Object `EphemeralMessageParameters`, see the [documentation](https://core.telegram.org/bots/api#ephemeralmessageparameters).

    No description yet.
    """

    receiver_user_id: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Identifier of the user who will receive the message; required
    unless the message is sent as an ephemeral reply to a callback query. If omitted,
    then the parameter chat_id of the method is ignored. If specified together
    with callback_query_id, then it must be the identifier of the user who pressed
    the button. Must be omitted for messages sent in chats where the bot isn't
    a member, unless the message is a reply to an ephemeral message. It is not
    guaranteed that the user will receive the message, especially if they are
    offline. See here for more details."""

    callback_query_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Identifier of the callback query which triggered the message,
    if any. If specified and receiver_user_id is omitted, then the message
    is sent as an ephemeral reply to the callback query and will be shown only
    to the user who pressed the button. Ephemeral replies can't be sent to callback
    queries from messages in channel direct messages chats. The bot must still
    answer the callback query using answerCallbackQuery."""

    replace_callback_query_message: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the ephemeral message must be shown in place of the
    original message. Must be False for callback queries from ephemeral messages,
    which must be edited using regular editEphemeralMessage... methods."""


class MessageOriginUser(MessageOrigin, kw_only=True):
    """Object `MessageOriginUser`, see the [documentation](https://core.telegram.org/bots/api#messageoriginuser).

    The message was originally sent by a known user.
    """

    date: datetime = field(converter=From[datetime | int])
    """Date the message was sent originally in Unix time."""

    sender_user: User = field()
    """User that sent the message originally."""

    type: Literal["user"] = field(default="user")
    """Type of the message origin, always `user`."""


class MessageOriginHiddenUser(MessageOrigin, kw_only=True):
    """Object `MessageOriginHiddenUser`, see the [documentation](https://core.telegram.org/bots/api#messageoriginhiddenuser).

    The message was originally sent by an unknown user.
    """

    date: datetime = field(converter=From[datetime | int])
    """Date the message was sent originally in Unix time."""

    sender_user_name: str = field()
    """Name of the user that sent the message originally."""

    type: Literal["hidden_user"] = field(default="hidden_user")
    """Type of the message origin, always `hidden_user`."""


class MessageOriginChat(MessageOrigin, kw_only=True):
    """Object `MessageOriginChat`, see the [documentation](https://core.telegram.org/bots/api#messageoriginchat).

    The message was originally sent on behalf of a chat to a group chat.
    """

    date: datetime = field(converter=From[datetime | int])
    """Date the message was sent originally in Unix time."""

    sender_chat: Chat = field()
    """Chat that sent the message originally."""

    type: Literal["chat"] = field(default="chat")
    """Type of the message origin, always `chat`."""

    author_signature: Option[str] = field(default=..., converter=From[str | None])
    """Optional. For messages originally sent by an anonymous chat administrator,
    original message author signature."""


class MessageOriginChannel(MessageOrigin, kw_only=True):
    """Object `MessageOriginChannel`, see the [documentation](https://core.telegram.org/bots/api#messageoriginchannel).

    The message was originally sent to a channel chat.
    """

    date: datetime = field(converter=From[datetime | int])
    """Date the message was sent originally in Unix time."""

    chat: Chat = field()
    """Channel chat to which the message was originally sent."""

    message_id: int = field()
    """Unique message identifier inside the chat."""

    type: Literal["channel"] = field(default="channel")
    """Type of the message origin, always `channel`."""

    author_signature: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Signature of the original post author."""


class PhotoSize(Model, kw_only=True):
    """Object `PhotoSize`, see the [documentation](https://core.telegram.org/bots/api#photosize).

    This object represents one size of a photo or a file / sticker thumbnail.
    """

    file_id: str = field()
    """Identifier for this file, which can be used to download or reuse the file."""

    file_unique_id: str = field()
    """Unique identifier for this file, which is supposed to be the same over time
    and for different bots. Can't be used to download or reuse the file."""

    width: int = field()
    """Photo width."""

    height: int = field()
    """Photo height."""

    file_size: Option[int] = field(default=..., converter=From[int | None])
    """Optional. File size in bytes."""


class Animation(Model, kw_only=True):
    """Object `Animation`, see the [documentation](https://core.telegram.org/bots/api#animation).

    This object represents an animation file (GIF or H.264/MPEG-4 AVC video without sound).
    """

    file_id: str = field()
    """Identifier for this file, which can be used to download or reuse the file."""

    file_unique_id: str = field()
    """Unique identifier for this file, which is supposed to be the same over time
    and for different bots. Can't be used to download or reuse the file."""

    width: int = field()
    """Video width as defined by the sender."""

    height: int = field()
    """Video height as defined by the sender."""

    duration: int = field()
    """Duration of the video in seconds as defined by the sender."""

    thumbnail: Option[PhotoSize] = field(default=..., converter=From["PhotoSize | None"])
    """Optional. Animation thumbnail as defined by the sender."""

    file_name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Original animation filename as defined by the sender."""

    mime_type: Option[str] = field(default=..., converter=From[str | None])
    """Optional. MIME type of the file as defined by the sender."""

    file_size: Option[int] = field(default=..., converter=From[int | None])
    """Optional. File size in bytes. It can be bigger than 2^31 and some programming
    languages may have difficulty/silent defects in interpreting it. But
    it has at most 52 significant bits, so a signed 64-bit integer or double-precision
    float type are safe for storing this value."""


class Audio(Model, kw_only=True):
    """Object `Audio`, see the [documentation](https://core.telegram.org/bots/api#audio).

    This object represents an audio file to be treated as music by the Telegram clients.
    """

    file_id: str = field()
    """Identifier for this file, which can be used to download or reuse the file."""

    file_unique_id: str = field()
    """Unique identifier for this file, which is supposed to be the same over time
    and for different bots. Can't be used to download or reuse the file."""

    duration: int = field()
    """Duration of the audio in seconds as defined by the sender."""

    performer: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Performer of the audio as defined by the sender or by audio tags."""

    title: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Title of the audio as defined by the sender or by audio tags."""

    file_name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Original filename as defined by the sender."""

    mime_type: Option[str] = field(default=..., converter=From[str | None])
    """Optional. MIME type of the file as defined by the sender."""

    file_size: Option[int] = field(default=..., converter=From[int | None])
    """Optional. File size in bytes. It can be bigger than 2^31 and some programming
    languages may have difficulty/silent defects in interpreting it. But
    it has at most 52 significant bits, so a signed 64-bit integer or double-precision
    float type are safe for storing this value."""

    thumbnail: Option[PhotoSize] = field(default=..., converter=From["PhotoSize | None"])
    """Optional. Thumbnail of the album cover to which the music file belongs."""


class Document(Model, kw_only=True):
    """Object `Document`, see the [documentation](https://core.telegram.org/bots/api#document).

    This object represents a general file (as opposed to photos, voice messages and audio files).
    """

    file_id: str = field()
    """Identifier for this file, which can be used to download or reuse the file."""

    file_unique_id: str = field()
    """Unique identifier for this file, which is supposed to be the same over time
    and for different bots. Can't be used to download or reuse the file."""

    thumbnail: Option[PhotoSize] = field(default=..., converter=From["PhotoSize | None"])
    """Optional. Document thumbnail as defined by the sender."""

    file_name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Original filename as defined by the sender."""

    mime_type: Option[str] = field(default=..., converter=From[str | None])
    """Optional. MIME type of the file as defined by the sender."""

    file_size: Option[int] = field(default=..., converter=From[int | None])
    """Optional. File size in bytes. It can be bigger than 2^31 and some programming
    languages may have difficulty/silent defects in interpreting it. But
    it has at most 52 significant bits, so a signed 64-bit integer or double-precision
    float type are safe for storing this value."""


class LivePhoto(Model, kw_only=True):
    """Object `LivePhoto`, see the [documentation](https://core.telegram.org/bots/api#livephoto).

    This object represents a live photo.
    """

    file_id: str = field()
    """Identifier for the video file which can be used to download or reuse the file."""

    file_unique_id: str = field()
    """Unique identifier for the video file which is supposed to be the same over
    time and for different bots. Can't be used to download or reuse the file."""

    width: int = field()
    """Video width as defined by the sender."""

    height: int = field()
    """Video height as defined by the sender."""

    duration: int = field()
    """Duration of the video in seconds as defined by the sender."""

    photo: Option[list[PhotoSize]] = field(default=..., converter=From[list["PhotoSize"] | None])
    """Optional. Available sizes of the corresponding static photo."""

    mime_type: Option[str] = field(default=..., converter=From[str | None])
    """Optional. MIME type of the file as defined by the sender."""

    file_size: Option[int] = field(default=..., converter=From[int | None])
    """Optional. File size in bytes. It can be bigger than 2^31 and some programming
    languages may have difficulty/silent defects in interpreting it. But
    it has at most 52 significant bits, so a signed 64-bit integer or double-precision
    float type are safe for storing this value."""


class Story(Model, kw_only=True):
    """Object `Story`, see the [documentation](https://core.telegram.org/bots/api#story).

    This object represents a story.
    """

    chat: Chat = field()
    """Chat that posted the story."""

    id: int = field()
    """Unique identifier for the story in the chat."""


class VideoQuality(Model, kw_only=True):
    """Object `VideoQuality`, see the [documentation](https://core.telegram.org/bots/api#videoquality).

    This object represents a video file of a specific quality.
    """

    file_id: str = field()
    """Identifier for this file, which can be used to download or reuse the file."""

    file_unique_id: str = field()
    """Unique identifier for this file, which is supposed to be the same over time
    and for different bots. Can't be used to download or reuse the file."""

    width: int = field()
    """Video width."""

    height: int = field()
    """Video height."""

    codec: str = field()
    """Codec that was used to encode the video, for example, `h264`, `h265`, or
    `av01`."""

    file_size: Option[int] = field(default=..., converter=From[int | None])
    """Optional. File size in bytes. It can be bigger than 2^31 and some programming
    languages may have difficulty/silent defects in interpreting it. But
    it has at most 52 significant bits, so a signed 64-bit integer or double-precision
    float type are safe for storing this value."""


class Video(Model, kw_only=True):
    """Object `Video`, see the [documentation](https://core.telegram.org/bots/api#video).

    This object represents a video file.
    """

    file_id: str = field()
    """Identifier for this file, which can be used to download or reuse the file."""

    file_unique_id: str = field()
    """Unique identifier for this file, which is supposed to be the same over time
    and for different bots. Can't be used to download or reuse the file."""

    width: int = field()
    """Video width as defined by the sender."""

    height: int = field()
    """Video height as defined by the sender."""

    duration: int = field()
    """Duration of the video in seconds as defined by the sender."""

    thumbnail: Option[PhotoSize] = field(default=..., converter=From["PhotoSize | None"])
    """Optional. Video thumbnail."""

    cover: Option[list[PhotoSize]] = field(default=..., converter=From[list["PhotoSize"] | None])
    """Optional. Available sizes of the cover of the video in the message."""

    start_timestamp: Option[timedelta] = field(default=..., converter=From[timedelta | int | None])
    """Optional. Timestamp in seconds from which the video will play in the message."""

    qualities: Option[list[VideoQuality]] = field(default=..., converter=From[list["VideoQuality"] | None])
    """Optional. List of available qualities of the video."""

    file_name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Original filename as defined by the sender."""

    mime_type: Option[str] = field(default=..., converter=From[str | None])
    """Optional. MIME type of the file as defined by the sender."""

    file_size: Option[int] = field(default=..., converter=From[int | None])
    """Optional. File size in bytes. It can be bigger than 2^31 and some programming
    languages may have difficulty/silent defects in interpreting it. But
    it has at most 52 significant bits, so a signed 64-bit integer or double-precision
    float type are safe for storing this value."""


class VideoNote(Model, kw_only=True):
    """Object `VideoNote`, see the [documentation](https://core.telegram.org/bots/api#videonote).

    This object represents a video message.
    """

    file_id: str = field()
    """Identifier for this file, which can be used to download or reuse the file."""

    file_unique_id: str = field()
    """Unique identifier for this file, which is supposed to be the same over time
    and for different bots. Can't be used to download or reuse the file."""

    length: int = field()
    """Video width and height (diameter of the video message) as defined by the
    sender."""

    duration: int = field()
    """Duration of the video in seconds as defined by the sender."""

    thumbnail: Option[PhotoSize] = field(default=..., converter=From["PhotoSize | None"])
    """Optional. Video thumbnail."""

    file_size: Option[int] = field(default=..., converter=From[int | None])
    """Optional. File size in bytes."""


class Voice(Model, kw_only=True):
    """Object `Voice`, see the [documentation](https://core.telegram.org/bots/api#voice).

    This object represents a voice note.
    """

    file_id: str = field()
    """Identifier for this file, which can be used to download or reuse the file."""

    file_unique_id: str = field()
    """Unique identifier for this file, which is supposed to be the same over time
    and for different bots. Can't be used to download or reuse the file."""

    duration: int = field()
    """Duration of the audio in seconds as defined by the sender."""

    mime_type: Option[str] = field(default=..., converter=From[str | None])
    """Optional. MIME type of the file as defined by the sender."""

    file_size: Option[int] = field(default=..., converter=From[int | None])
    """Optional. File size in bytes. It can be bigger than 2^31 and some programming
    languages may have difficulty/silent defects in interpreting it. But
    it has at most 52 significant bits, so a signed 64-bit integer or double-precision
    float type are safe for storing this value."""


class Widget(Model, kw_only=True):
    """Object `Widget`, see the [documentation](https://core.telegram.org/bots/api#widget).

    This object describes an HTML widget.
    """

    html: str = field()
    """HTML code of the widget."""

    id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Unique identifier of the shared widget, which can be used to send
    the widget again using the method sendSharedWidget; omitted if the widget
    isn't shared."""

    width: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Width of the widget in logical pixels; omitted if the widget must
    occupy the whole width of the message bubble."""

    height: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Height of the widget in logical pixels; omitted if the height
    of the widget isn't fixed."""

    public_data: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Public data of the widget, which is available wherever the widget
    is shown. All messages with a shared widget have the same public data."""

    chat_data: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Data of the widget, which is specific to the message."""


class PaidMediaInfo(Model, kw_only=True):
    """Object `PaidMediaInfo`, see the [documentation](https://core.telegram.org/bots/api#paidmediainfo).

    Describes the paid media added to a message.
    """

    star_count: int = field()
    """The number of Telegram Stars that must be paid to buy access to the media."""

    paid_media: list[Sum[PaidMediaLivePhoto, PaidMediaPhoto, PaidMediaPreview, PaidMediaVideo]] = field(
        converter=From[list["PaidMediaLivePhoto | PaidMediaPhoto | PaidMediaPreview | PaidMediaVideo"]]
    )
    """Information about the paid media."""


class PaidMediaLivePhoto(PaidMedia, kw_only=True):
    """Object `PaidMediaLivePhoto`, see the [documentation](https://core.telegram.org/bots/api#paidmedialivephoto).

    The paid media is a live photo.
    """

    live_photo: LivePhoto = field()
    """The photo."""

    type: Literal["live_photo"] = field(default="live_photo")
    """Type of the paid media, always `live_photo`."""


class PaidMediaPhoto(PaidMedia, kw_only=True):
    """Object `PaidMediaPhoto`, see the [documentation](https://core.telegram.org/bots/api#paidmediaphoto).

    The paid media is a photo.
    """

    photo: list[PhotoSize] = field()
    """The photo."""

    type: Literal["photo"] = field(default="photo")
    """Type of the paid media, always `photo`."""


class PaidMediaPreview(PaidMedia, kw_only=True):
    """Object `PaidMediaPreview`, see the [documentation](https://core.telegram.org/bots/api#paidmediapreview).

    The paid media isn't available before the payment.
    """

    type: Literal["preview"] = field(default="preview")
    """Type of the paid media, always `preview`."""

    width: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Media width as defined by the sender."""

    height: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Media height as defined by the sender."""

    duration: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Duration of the media in seconds as defined by the sender."""


class PaidMediaVideo(PaidMedia, kw_only=True):
    """Object `PaidMediaVideo`, see the [documentation](https://core.telegram.org/bots/api#paidmediavideo).

    The paid media is a video.
    """

    video: Video = field()
    """The video."""

    type: Literal["video"] = field(default="video")
    """Type of the paid media, always `video`."""


class Contact(Model, kw_only=True):
    """Object `Contact`, see the [documentation](https://core.telegram.org/bots/api#contact).

    This object represents a phone contact.
    """

    phone_number: str = field()
    """Contact's phone number."""

    first_name: str = field()
    """Contact's first name."""

    last_name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Contact's last name."""

    user_id: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Contact's user identifier in Telegram. This number may have
    more than 32 significant bits and some programming languages may have difficulty/silent
    defects in interpreting it. But it has at most 52 significant bits, so a 64-bit
    integer or double-precision float type are safe for storing this identifier."""

    vcard: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Additional data about the contact in the form of a vCard."""


class Dice(Model, kw_only=True):
    """Object `Dice`, see the [documentation](https://core.telegram.org/bots/api#dice).

    This object represents an animated emoji that displays a random value.
    """

    emoji: DiceEmoji = field()
    """Emoji on which the dice throw animation is based."""

    value: int = field()
    """Value of the dice, 1-6 for `🎲`, `🎯` and `🎳` base emoji, 1-5 for `🏀` and `⚽` base
    emoji, 1-64 for `🎰` base emoji."""


class Link(Model, kw_only=True):
    """Object `Link`, see the [documentation](https://core.telegram.org/bots/api#link).

    Represents an HTTP link.
    """

    url: str = field()
    """URL of the link."""


class PollMedia(Model, kw_only=True):
    """Object `PollMedia`, see the [documentation](https://core.telegram.org/bots/api#pollmedia).

    At most one of the optional fields can be present in any given object.
    """

    animation: Option[Animation] = field(default=..., converter=From["Animation | None"])
    """Optional. Media is an animation, information about the animation."""

    audio: Option[Audio] = field(default=..., converter=From["Audio | None"])
    """Optional. Media is an audio file, information about the file; currently,
    can't be received in a poll option."""

    document: Option[Document] = field(default=..., converter=From["Document | None"])
    """Optional. Media is a general file, information about the file; currently,
    can't be received in a poll option."""

    link: Option[Link] = field(default=..., converter=From["Link | None"])
    """Optional. The HTTP link attached to the poll option."""

    live_photo: Option[LivePhoto] = field(default=..., converter=From["LivePhoto | None"])
    """Optional. Media is a live photo, information about the live photo."""

    location: Option[Location] = field(default=..., converter=From["Location | None"])
    """Optional. Media is a shared location, information about the location."""

    photo: Option[list[PhotoSize]] = field(default=..., converter=From[list["PhotoSize"] | None])
    """Optional. Media is a photo, available sizes of the photo."""

    sticker: Option[Sticker] = field(default=..., converter=From["Sticker | None"])
    """Optional. Media is a sticker, information about the sticker; currently,
    for poll options only."""

    venue: Option[Venue] = field(default=..., converter=From["Venue | None"])
    """Optional. Media is a venue, information about the venue."""

    video: Option[Video] = field(default=..., converter=From["Video | None"])
    """Optional. Media is a video, information about the video."""


class PollOption(Model, kw_only=True):
    """Object `PollOption`, see the [documentation](https://core.telegram.org/bots/api#polloption).

    This object contains information about one answer option in a poll.
    """

    persistent_id: str = field()
    """Unique identifier of the option, persistent on option addition and deletion."""

    text: str = field()
    """Option text, 1-100 characters."""

    voter_count: int = field()
    """Number of users who voted for this option; may be 0 if unknown."""

    text_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. Special entities that appear in the option text. Currently,
    only custom emoji entities are allowed in poll option texts."""

    media: Option[PollMedia] = field(default=..., converter=From["PollMedia | None"])
    """Optional. Media added to the poll option."""

    added_by_user: Option[User] = field(default=..., converter=From["User | None"])
    """Optional. User who added the option; omitted if the option wasn't added
    by a user after poll creation."""

    added_by_chat: Option[Chat] = field(default=..., converter=From["Chat | None"])
    """Optional. Chat that added the option; omitted if the option wasn't added
    by a chat after poll creation."""

    addition_date: Option[datetime] = field(default=..., converter=From[datetime | int | None])
    """Optional. Point in time (Unix timestamp) when the option was added; omitted
    if the option existed in the original poll."""


class InputPollOption(Model, kw_only=True):
    """Object `InputPollOption`, see the [documentation](https://core.telegram.org/bots/api#inputpolloption).

    This object contains information about one answer option in a poll to be sent.
    """

    text: str = field()
    """Option text, 1-100 characters."""

    text_parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("text_parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the text. See formatting options
    for more details. Currently, only custom emoji entities are allowed."""

    text_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. A JSON-serialized list of special entities that appear in the
    poll option text. It can be specified instead of text_parse_mode."""

    media: Option[
        Sum[
            InputMediaAnimation,
            InputMediaLink,
            InputMediaLivePhoto,
            InputMediaLocation,
            InputMediaPhoto,
            InputMediaSticker,
            InputMediaVenue,
            InputMediaVideo,
        ]
    ] = field(
        default=...,
        converter=From[
            "InputMediaAnimation | InputMediaLink | InputMediaLivePhoto | InputMediaLocation | InputMediaPhoto | InputMediaSticker | InputMediaVenue | InputMediaVideo | None"
        ],
    )
    """Optional. Media added to the poll option."""


class PollAnswer(Model, kw_only=True):
    """Object `PollAnswer`, see the [documentation](https://core.telegram.org/bots/api#pollanswer).

    This object represents an answer of a user in a non-anonymous poll.
    """

    poll_id: str = field()
    """Unique poll identifier."""

    option_ids: list[int] = field()
    """0-based identifiers of chosen answer options. May be empty if the vote was
    retracted."""

    option_persistent_ids: list[str] = field()
    """Persistent identifiers of the chosen answer options. May be empty if the
    vote was retracted."""

    voter_chat: Option[Chat] = field(default=..., converter=From["Chat | None"])
    """Optional. The chat that changed the answer to the poll, if the voter is anonymous."""

    user: Option[User] = field(default=..., converter=From["User | None"])
    """Optional. The user that changed the answer to the poll, if the voter isn't
    anonymous."""


class Poll(Model, kw_only=True):
    """Object `Poll`, see the [documentation](https://core.telegram.org/bots/api#poll).

    This object contains information about a poll.
    """

    id: str = field()
    """Unique poll identifier."""

    question: str = field()
    """Poll question, 1-300 characters."""

    options: list[PollOption] = field()
    """List of poll options."""

    total_voter_count: int = field()
    """Total number of users that voted in the poll."""

    is_closed: bool = field()
    """True, if the poll is closed."""

    is_anonymous: bool = field()
    """True, if the poll is anonymous."""

    allows_multiple_answers: bool = field()
    """True, if the poll allows multiple answers."""

    allows_revoting: bool = field()
    """True, if the poll allows to change the chosen answer options."""

    members_only: bool = field()
    """True if voting is limited to users who have been members of the chat where
    the poll was originally sent for more than 24 hours."""

    question_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. Special entities that appear in the question. Currently, only
    custom emoji entities are allowed in poll questions."""

    type: PollType = field(default=PollType.REGULAR)
    """Poll type, currently can be `regular` or `quiz`."""

    country_codes: Option[list[str]] = field(default=..., converter=From[list[str] | None])
    """Optional. A list of two-letter ISO 3166-1 alpha-2 country codes indicating
    the countries from which users can vote in the poll. The country code `FT`
    is used for users with anonymous numbers. If omitted, then users from any
    country can participate in the poll."""

    correct_option_ids: Option[list[int]] = field(default=..., converter=From[list[int] | None])
    """Optional. Array of 0-based identifiers of the correct answer options.
    Available only for polls in quiz mode which are closed or were sent (not forwarded)
    by the bot or to the private chat with the bot."""

    explanation: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Text that is shown when a user chooses an incorrect answer or taps
    on the lamp icon in a quiz-style poll, 0-200 characters."""

    explanation_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. Special entities like usernames, URLs, bot commands, etc. that
    appear in the explanation."""

    explanation_media: Option[PollMedia] = field(default=..., converter=From["PollMedia | None"])
    """Optional. Media added to the quiz explanation."""

    open_period: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Amount of time in seconds the poll will be active after creation."""

    close_date: Option[datetime] = field(default=..., converter=From[datetime | int | None])
    """Optional. Point in time (Unix timestamp) when the poll will be automatically
    closed."""

    description: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Description of the poll; for polls inside the Message object
    only."""

    description_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. Special entities like usernames, URLs, bot commands, etc. that
    appear in the description."""

    media: Option[PollMedia] = field(default=..., converter=From["PollMedia | None"])
    """Optional. Media added to the poll description; for polls inside the Message
    object only."""


class ChecklistTask(Model, kw_only=True):
    """Object `ChecklistTask`, see the [documentation](https://core.telegram.org/bots/api#checklisttask).

    Describes a task in a checklist.
    """

    id: int = field()
    """Unique identifier of the task."""

    text: str = field()
    """Text of the task."""

    text_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. Special entities that appear in the task text."""

    completed_by_user: Option[User] = field(default=..., converter=From["User | None"])
    """Optional. User that completed the task; omitted if the task wasn't completed
    by a user."""

    completed_by_chat: Option[Chat] = field(default=..., converter=From["Chat | None"])
    """Optional. Chat that completed the task; omitted if the task wasn't completed
    by a chat."""

    completion_date: Option[datetime] = field(default=..., converter=From[datetime | int | None])
    """Optional. Point in time (Unix timestamp) when the task was completed; 0
    if the task wasn't completed."""


class Checklist(Model, kw_only=True):
    """Object `Checklist`, see the [documentation](https://core.telegram.org/bots/api#checklist).

    Describes a checklist.
    """

    title: str = field()
    """Title of the checklist."""

    tasks: list[ChecklistTask] = field()
    """List of tasks in the checklist."""

    title_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. Special entities that appear in the checklist title."""

    others_can_add_tasks: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if users other than the creator of the list can add tasks
    to the list."""

    others_can_mark_tasks_as_done: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if users other than the creator of the list can mark tasks
    as done or not done."""


class InputChecklistTask(Model, kw_only=True):
    """Object `InputChecklistTask`, see the [documentation](https://core.telegram.org/bots/api#inputchecklisttask).

    Describes a task to add to a checklist.
    """

    id: int = field()
    """Unique identifier of the task; must be positive and unique among all task
    identifiers currently present in the checklist."""

    text: str = field()
    """Text of the task; 1-100 characters after entities parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the text. See formatting options
    for more details."""

    text_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the text, which can be
    specified instead of parse_mode. Currently, only bold, italic, underline,
    strikethrough, spoiler, custom_emoji, and date_time entities are allowed."""


class InputChecklist(Model, kw_only=True):
    """Object `InputChecklist`, see the [documentation](https://core.telegram.org/bots/api#inputchecklist).

    Describes a checklist to create.
    """

    title: str = field()
    """Title of the checklist; 1-255 characters after entities parsing."""

    tasks: list[InputChecklistTask] = field()
    """List of 1-30 tasks in the checklist."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the title. See formatting options
    for more details."""

    title_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the title, which can be
    specified instead of parse_mode. Currently, only bold, italic, underline,
    strikethrough, spoiler, custom_emoji, and date_time entities are allowed."""

    others_can_add_tasks: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if other users can add tasks to the checklist."""

    others_can_mark_tasks_as_done: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if other users can mark tasks as done or not done in the
    checklist."""


class Location(Model, kw_only=True):
    """Object `Location`, see the [documentation](https://core.telegram.org/bots/api#location).

    This object represents a point on the map.
    """

    latitude: float = field()
    """Latitude as defined by the sender."""

    longitude: float = field()
    """Longitude as defined by the sender."""

    horizontal_accuracy: Option[float] = field(default=..., converter=From[float | None])
    """Optional. The radius of uncertainty for the location, measured in meters;
    0-1500."""

    live_period: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Time relative to the message sending date, during which the location
    can be updated; in seconds. For active live locations only."""

    heading: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The direction in which user is moving, in degrees; 1-360. For
    active live locations only."""

    proximity_alert_radius: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The maximum distance for proximity alerts about approaching
    another chat member, in meters. For sent live locations only."""


class Venue(Model, kw_only=True):
    """Object `Venue`, see the [documentation](https://core.telegram.org/bots/api#venue).

    This object represents a venue.
    """

    location: Location = field()
    """Venue location. Can't be a live location."""

    title: str = field()
    """Name of the venue."""

    address: str = field()
    """Address of the venue."""

    foursquare_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Foursquare identifier of the venue."""

    foursquare_type: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Foursquare type of the venue. (For example, `arts_entertainment/default`,
    `arts_entertainment/aquarium` or `food/icecream`.)."""

    google_place_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Google Places identifier of the venue."""

    google_place_type: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Google Places type of the venue. (See supported types.)."""


class WebAppData(Model, kw_only=True):
    """Object `WebAppData`, see the [documentation](https://core.telegram.org/bots/api#webappdata).

    Describes data sent from a Web App to the bot.
    """

    data: str = field()
    """The data. Be aware that a bad client can send arbitrary data in this field."""

    button_text: str = field()
    """Text of the web_app keyboard button from which the Web App was opened. Be
    aware that a bad client can send arbitrary data in this field."""


class ProximityAlertTriggered(Model, kw_only=True):
    """Object `ProximityAlertTriggered`, see the [documentation](https://core.telegram.org/bots/api#proximityalerttriggered).

    This object represents the content of a service message, sent whenever a user in the chat triggers a proximity alert set by another user.
    """

    traveler: User = field()
    """User that triggered the alert."""

    watcher: User = field()
    """User that set the alert."""

    distance: int = field()
    """The distance between the users."""


class MessageAutoDeleteTimerChanged(Model, kw_only=True):
    """Object `MessageAutoDeleteTimerChanged`, see the [documentation](https://core.telegram.org/bots/api#messageautodeletetimerchanged).

    This object represents a service message about a change in auto-delete timer settings.
    """

    message_auto_delete_time: int = field()
    """New auto-delete time for messages in the chat; in seconds."""


class ManagedBotCreated(Model, kw_only=True):
    """Object `ManagedBotCreated`, see the [documentation](https://core.telegram.org/bots/api#managedbotcreated).

    This object contains information about the bot that was created to be managed by the current bot.
    """

    bot: User = field()
    """Information about the bot. The bot's token can be fetched using the method
    getManagedBotToken."""


class ManagedBotUpdated(Model, kw_only=True):
    """Object `ManagedBotUpdated`, see the [documentation](https://core.telegram.org/bots/api#managedbotupdated).

    This object contains information about the creation, token update, or owner update of a bot that is managed by the current bot.
    """

    user: User = field()
    """User that created the bot."""

    bot: User = field()
    """Information about the bot. Token of the bot can be fetched using the method
    getManagedBotToken."""

    @magic_property
    def user_id(self) -> int:
        """`user_id` instead of `user.id`."""
        return self.user.id


class BotSubscriptionUpdated(Model, kw_only=True):
    """Object `BotSubscriptionUpdated`, see the [documentation](https://core.telegram.org/bots/api#botsubscriptionupdated).

    This object contains information about changes to a user payment subscription toward the current bot.
    """

    user: User = field()
    """User who subscribed for payments toward the bot."""

    invoice_payload: str = field()
    """Bot-specified invoice payload."""

    state: Literal["canceled", "active", "failed"] = field(default="canceled")
    """The new state of the subscription. Currently, it can be one of `canceled`
    if the user canceled the subscription, `active` if the user re-enabled
    a previously canceled subscription, or `failed` if payment for the subscription
    failed."""


class MessageGenerationStopped(Model, kw_only=True):
    """Object `MessageGenerationStopped`, see the [documentation](https://core.telegram.org/bots/api#messagegenerationstopped).

    This object describes an update about a user stopping message generation.
    """

    chat: Chat = field()
    """Chat in which the message is generated."""

    draft_id: int = field()
    """Unique identifier of the message draft which was stopped."""

    message_thread_id: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Unique identifier of the message thread in which the message
    is generated."""


class PollOptionAdded(Model, kw_only=True):
    """Object `PollOptionAdded`, see the [documentation](https://core.telegram.org/bots/api#polloptionadded).

    Describes a service message about an option added to a poll.
    """

    option_persistent_id: str = field()
    """Unique identifier of the added option."""

    option_text: str = field()
    """Option text."""

    poll_message: Option[TypeAliases.AccessibleMessage] = field(
        default=..., converter=From["Message | InaccessibleMessage | None"]
    )
    """Optional. Message containing the poll to which the option was added, if
    known. Note that the Message object in this field will not contain the reply_to_message
    field even if it itself is a reply."""

    option_text_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. Special entities that appear in the option_text."""


class PollOptionDeleted(Model, kw_only=True):
    """Object `PollOptionDeleted`, see the [documentation](https://core.telegram.org/bots/api#polloptiondeleted).

    Describes a service message about an option deleted from a poll.
    """

    option_persistent_id: str = field()
    """Unique identifier of the deleted option."""

    option_text: str = field()
    """Option text."""

    poll_message: Option[TypeAliases.AccessibleMessage] = field(
        default=..., converter=From["Message | InaccessibleMessage | None"]
    )
    """Optional. Message containing the poll from which the option was deleted,
    if known. Note that the Message object in this field will not contain the
    reply_to_message field even if it itself is a reply."""

    option_text_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. Special entities that appear in the option_text."""


class ChatBoostAdded(Model, kw_only=True):
    """Object `ChatBoostAdded`, see the [documentation](https://core.telegram.org/bots/api#chatboostadded).

    This object represents a service message about a user boosting a chat.
    """

    boost_count: int = field()
    """Number of boosts added by the user."""


class BackgroundFillSolid(BackgroundFill, kw_only=True):
    """Object `BackgroundFillSolid`, see the [documentation](https://core.telegram.org/bots/api#backgroundfillsolid).

    The background is filled using the selected color.
    """

    color: int = field()
    """The color of the background fill in the RGB24 format."""

    type: Literal["solid"] = field(default="solid")
    """Type of the background fill, always `solid`."""


class BackgroundFillGradient(BackgroundFill, kw_only=True):
    """Object `BackgroundFillGradient`, see the [documentation](https://core.telegram.org/bots/api#backgroundfillgradient).

    The background is a gradient fill.
    """

    top_color: int = field()
    """Top color of the gradient in the RGB24 format."""

    bottom_color: int = field()
    """Bottom color of the gradient in the RGB24 format."""

    rotation_angle: int = field()
    """Clockwise rotation angle of the background fill in degrees; 0-359."""

    type: Literal["gradient"] = field(default="gradient")
    """Type of the background fill, always `gradient`."""


class BackgroundFillFreeformGradient(BackgroundFill, kw_only=True):
    """Object `BackgroundFillFreeformGradient`, see the [documentation](https://core.telegram.org/bots/api#backgroundfillfreeformgradient).

    The background is a freeform gradient that rotates after every message in the chat.
    """

    colors: list[int] = field()
    """A list of the 3 or 4 base colors that are used to generate the freeform gradient
    in the RGB24 format."""

    type: Literal["freeform_gradient"] = field(default="freeform_gradient")
    """Type of the background fill, always `freeform_gradient`."""


class BackgroundTypeFill(BackgroundType, kw_only=True):
    """Object `BackgroundTypeFill`, see the [documentation](https://core.telegram.org/bots/api#backgroundtypefill).

    The background is automatically filled based on the selected colors.
    """

    fill: TypeAliases.BackgroundFill = field(
        converter=From["BackgroundFillSolid | BackgroundFillGradient | BackgroundFillFreeformGradient"]
    )
    """The background fill."""

    dark_theme_dimming: int = field()
    """Dimming of the background in dark themes, as a percentage; 0-100."""

    type: Literal["fill"] = field(default="fill")
    """Type of the background, always `fill`."""


class BackgroundTypeWallpaper(BackgroundType, kw_only=True):
    """Object `BackgroundTypeWallpaper`, see the [documentation](https://core.telegram.org/bots/api#backgroundtypewallpaper).

    The background is a wallpaper in the JPEG format.
    """

    document: Document = field()
    """Document with the wallpaper."""

    dark_theme_dimming: int = field()
    """Dimming of the background in dark themes, as a percentage; 0-100."""

    type: Literal["wallpaper"] = field(default="wallpaper")
    """Type of the background, always `wallpaper`."""

    is_blurred: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the wallpaper is downscaled to fit in a 450x450 square
    and then box-blurred with radius 12."""

    is_moving: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the background moves slightly when the device is tilted."""


class BackgroundTypePattern(BackgroundType, kw_only=True):
    """Object `BackgroundTypePattern`, see the [documentation](https://core.telegram.org/bots/api#backgroundtypepattern).

    The background is a .PNG or .TGV (gzipped subset of SVG with MIME type "application/x-tgwallpattern") pattern to be combined with the background fill chosen by the user.
    """

    document: Document = field()
    """Document with the pattern."""

    fill: TypeAliases.BackgroundFill = field(
        converter=From["BackgroundFillSolid | BackgroundFillGradient | BackgroundFillFreeformGradient"]
    )
    """The background fill that is combined with the pattern."""

    intensity: int = field()
    """Intensity of the pattern when it is shown above the filled background; 0-100."""

    type: Literal["pattern"] = field(default="pattern")
    """Type of the background, always `pattern`."""

    is_inverted: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the background fill must be applied only to the pattern
    itself. All other pixels are black in this case. For dark themes only."""

    is_moving: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the background moves slightly when the device is tilted."""


class BackgroundTypeChatTheme(BackgroundType, kw_only=True):
    """Object `BackgroundTypeChatTheme`, see the [documentation](https://core.telegram.org/bots/api#backgroundtypechattheme).

    The background is taken directly from a built-in chat theme.
    """

    theme_name: str = field()
    """Name of the chat theme, which is usually an emoji."""

    type: Literal["chat_theme"] = field(default="chat_theme")
    """Type of the background, always `chat_theme`."""


class ChatBackground(Model, kw_only=True):
    """Object `ChatBackground`, see the [documentation](https://core.telegram.org/bots/api#chatbackground).

    This object represents a chat background.
    """

    type: Sum[BackgroundTypeFill, BackgroundTypeWallpaper, BackgroundTypePattern, BackgroundTypeChatTheme] = field(
        converter=From["BackgroundTypeFill | BackgroundTypeWallpaper | BackgroundTypePattern | BackgroundTypeChatTheme"]
    )
    """Type of the background."""


class ChecklistTasksDone(Model, kw_only=True):
    """Object `ChecklistTasksDone`, see the [documentation](https://core.telegram.org/bots/api#checklisttasksdone).

    Describes a service message about checklist tasks marked as done or not done.
    """

    checklist_message: Option[Message] = field(default=..., converter=From["Message | None"])
    """Optional. Message containing the checklist whose tasks were marked as
    done or not done. Note that the Message object in this field will not contain
    the reply_to_message field even if it itself is a reply."""

    marked_as_done_task_ids: Option[list[int]] = field(default=..., converter=From[list[int] | None])
    """Optional. Identifiers of the tasks that were marked as done."""

    marked_as_not_done_task_ids: Option[list[int]] = field(default=..., converter=From[list[int] | None])
    """Optional. Identifiers of the tasks that were marked as not done."""


class ChecklistTasksAdded(Model, kw_only=True):
    """Object `ChecklistTasksAdded`, see the [documentation](https://core.telegram.org/bots/api#checklisttasksadded).

    Describes a service message about tasks added to a checklist.
    """

    tasks: list[ChecklistTask] = field()
    """List of tasks added to the checklist."""

    checklist_message: Option[Message] = field(default=..., converter=From["Message | None"])
    """Optional. Message containing the checklist to which the tasks were added.
    Note that the Message object in this field will not contain the reply_to_message
    field even if it itself is a reply."""


class CommunityChatAdded(Model, kw_only=True):
    """Object `CommunityChatAdded`, see the [documentation](https://core.telegram.org/bots/api#communitychatadded).

    Describes a service message about a chat or a bot being added to a community.
    """

    community: Community = field()
    """The new community to which the chat or the bot belongs."""


class CommunityChatJoined(Model, kw_only=True):
    """Object `CommunityChatJoined`, see the [documentation](https://core.telegram.org/bots/api#communitychatjoined).

    Describes a service message about a chat being joined by a user from a community.
    """

    community: Community = field()
    """The community from which the chat was joined."""


class CommunityChatRemoved(Model, kw_only=True):
    """Object `CommunityChatRemoved`, see the [documentation](https://core.telegram.org/bots/api#communitychatremoved).

    Describes a service message about a chat or a bot being removed from a community. Currently holds no information.
    """


class ForumTopicCreated(Model, kw_only=True):
    """Object `ForumTopicCreated`, see the [documentation](https://core.telegram.org/bots/api#forumtopiccreated).

    This object represents a service message about a new forum topic created in the chat.
    """

    name: str = field()
    """Name of the topic."""

    icon_color: TopicIconColor = field()
    """Color of the topic icon in RGB format."""

    icon_custom_emoji_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Unique identifier of the custom emoji shown as the topic icon."""

    is_name_implicit: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the name of the topic wasn't specified explicitly by
    its creator and likely needs to be changed by the bot."""


class ForumTopicClosed(Model, kw_only=True):
    """Object `ForumTopicClosed`, see the [documentation](https://core.telegram.org/bots/api#forumtopicclosed).

    This object represents a service message about a forum topic closed in the chat. Currently holds no information.
    """


class ForumTopicEdited(Model, kw_only=True):
    """Object `ForumTopicEdited`, see the [documentation](https://core.telegram.org/bots/api#forumtopicedited).

    This object represents a service message about an edited forum topic.
    """

    name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. New name of the topic, if it was edited."""

    icon_custom_emoji_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. New identifier of the custom emoji shown as the topic icon, if
    it was edited; an empty string if the icon was removed."""


class ForumTopicReopened(Model, kw_only=True):
    """Object `ForumTopicReopened`, see the [documentation](https://core.telegram.org/bots/api#forumtopicreopened).

    This object represents a service message about a forum topic reopened in the chat. Currently holds no information.
    """


class GeneralForumTopicHidden(Model, kw_only=True):
    """Object `GeneralForumTopicHidden`, see the [documentation](https://core.telegram.org/bots/api#generalforumtopichidden).

    This object represents a service message about General forum topic hidden in the chat. Currently holds no information.
    """


class GeneralForumTopicUnhidden(Model, kw_only=True):
    """Object `GeneralForumTopicUnhidden`, see the [documentation](https://core.telegram.org/bots/api#generalforumtopicunhidden).

    This object represents a service message about General forum topic unhidden in the chat. Currently holds no information.
    """


class SharedUser(Model, kw_only=True):
    """Object `SharedUser`, see the [documentation](https://core.telegram.org/bots/api#shareduser).

    This object contains information about a user that was shared with the bot using a KeyboardButtonRequestUsers button.
    """

    user_id: int = field()
    """Identifier of the shared user. This number may have more than 32 significant
    bits and some programming languages may have difficulty/silent defects
    in interpreting it. But it has at most 52 significant bits, so 64-bit integers
    or double-precision float types are safe for storing these identifiers.
    The bot may not have access to the user and could be unable to use this identifier,
    unless the user is already known to the bot by some other means."""

    first_name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. First name of the user, if the name was requested by the bot."""

    last_name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Last name of the user, if the name was requested by the bot."""

    username: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Username of the user, if the username was requested by the bot."""

    photo: Option[list[PhotoSize]] = field(default=..., converter=From[list["PhotoSize"] | None])
    """Optional. Available sizes of the chat photo, if the photo was requested
    by the bot."""


class UsersShared(Model, kw_only=True):
    """Object `UsersShared`, see the [documentation](https://core.telegram.org/bots/api#usersshared).

    This object contains information about the users whose identifiers were shared with the bot using a KeyboardButtonRequestUsers button.
    """

    request_id: int = field()
    """Identifier of the request."""

    users: list[SharedUser] = field()
    """Information about users shared with the bot."""


class ChatShared(Model, kw_only=True):
    """Object `ChatShared`, see the [documentation](https://core.telegram.org/bots/api#chatshared).

    This object contains information about a chat that was shared with the bot using a KeyboardButtonRequestChat button.
    """

    request_id: int = field()
    """Identifier of the request."""

    chat_id: int = field()
    """Identifier of the shared chat. This number may have more than 32 significant
    bits and some programming languages may have difficulty/silent defects
    in interpreting it. But it has at most 52 significant bits, so a 64-bit integer
    or double-precision float type are safe for storing this identifier. The
    bot may not have access to the chat and could be unable to use this identifier,
    unless the chat is already known to the bot by some other means."""

    title: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Title of the chat, if the title was requested by the bot."""

    username: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Username of the chat, if the username was requested by the bot
    and available."""

    photo: Option[list[PhotoSize]] = field(default=..., converter=From[list["PhotoSize"] | None])
    """Optional. Available sizes of the chat photo, if the photo was requested
    by the bot."""


class WriteAccessAllowed(Model, kw_only=True):
    """Object `WriteAccessAllowed`, see the [documentation](https://core.telegram.org/bots/api#writeaccessallowed).

    This object represents a service message about a user allowing a bot to write messages after adding it to the attachment menu, launching a Web App from a link, or accepting an explicit request from a Web App sent by the method requestWriteAccess, or about a user being invited to the private chat with the bot by the owner of the bot.
    """

    from_request: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the access was granted after the user accepted an explicit
    request from a Web App sent by the method requestWriteAccess."""

    web_app_name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Name of the Web App, if the access was granted when the Web App was
    launched from a link."""

    from_attachment_menu: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the access was granted when the bot was added to the attachment
    or side menu."""

    inviter: Option[User] = field(default=..., converter=From["User | None"])
    """Optional. The owner of the bot, if the access was granted when the owner invited
    the user to the private chat with the bot. Bot owners can invite up to 10 users
    at once by pressing the link https://t.me/botinvite/<bot_username>."""


class VideoChatScheduled(Model, kw_only=True):
    """Object `VideoChatScheduled`, see the [documentation](https://core.telegram.org/bots/api#videochatscheduled).

    This object represents a service message about a video chat scheduled in the chat.
    """

    start_date: datetime = field(converter=From[datetime | int])
    """Point in time (Unix timestamp) when the video chat is supposed to be started
    by a chat administrator."""


class VideoChatStarted(Model, kw_only=True):
    """Object `VideoChatStarted`, see the [documentation](https://core.telegram.org/bots/api#videochatstarted).

    This object represents a service message about a video chat started in the chat. Currently holds no information.
    """


class VideoChatEnded(Model, kw_only=True):
    """Object `VideoChatEnded`, see the [documentation](https://core.telegram.org/bots/api#videochatended).

    This object represents a service message about a video chat ended in the chat.
    """

    duration: int = field()
    """Video chat duration in seconds."""


class VideoChatParticipantsInvited(Model, kw_only=True):
    """Object `VideoChatParticipantsInvited`, see the [documentation](https://core.telegram.org/bots/api#videochatparticipantsinvited).

    This object represents a service message about new members invited to a video chat.
    """

    users: list[User] = field()
    """New members that were invited to the video chat."""


class PaidMessagePriceChanged(Model, kw_only=True):
    """Object `PaidMessagePriceChanged`, see the [documentation](https://core.telegram.org/bots/api#paidmessagepricechanged).

    Describes a service message about a change in the price of paid messages within a chat.
    """

    paid_message_star_count: int = field()
    """The new number of Telegram Stars that must be paid by non-administrator
    users of the supergroup chat for each sent message."""


class DirectMessagePriceChanged(Model, kw_only=True):
    """Object `DirectMessagePriceChanged`, see the [documentation](https://core.telegram.org/bots/api#directmessagepricechanged).

    Describes a service message about a change in the price of direct messages sent to a channel chat.
    """

    are_direct_messages_enabled: bool = field()
    """True, if direct messages are enabled for the channel chat; False otherwise."""

    direct_message_star_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The new number of Telegram Stars that must be paid by users for
    each direct message sent to the channel. Does not apply to users who have
    been exempted by administrators. Defaults to 0."""


class SuggestedPostApproved(Model, kw_only=True):
    """Object `SuggestedPostApproved`, see the [documentation](https://core.telegram.org/bots/api#suggestedpostapproved).

    Describes a service message about the approval of a suggested post.
    """

    send_date: datetime = field(converter=From[datetime | int])
    """Date when the post will be published."""

    suggested_post_message: Option[Message] = field(default=..., converter=From["Message | None"])
    """Optional. Message containing the suggested post. Note that the Message
    object in this field will not contain the reply_to_message field even if
    it itself is a reply."""

    price: Option[SuggestedPostPrice] = field(default=..., converter=From["SuggestedPostPrice | None"])
    """Optional. Amount paid for the post."""


class SuggestedPostApprovalFailed(Model, kw_only=True):
    """Object `SuggestedPostApprovalFailed`, see the [documentation](https://core.telegram.org/bots/api#suggestedpostapprovalfailed).

    Describes a service message about the failed approval of a suggested post. Currently, only caused by insufficient user funds at the time of approval.
    """

    price: SuggestedPostPrice = field()
    """Expected price of the post."""

    suggested_post_message: Option[Message] = field(default=..., converter=From["Message | None"])
    """Optional. Message containing the suggested post whose approval has failed.
    Note that the Message object in this field will not contain the reply_to_message
    field even if it itself is a reply."""


class SuggestedPostDeclined(Model, kw_only=True):
    """Object `SuggestedPostDeclined`, see the [documentation](https://core.telegram.org/bots/api#suggestedpostdeclined).

    Describes a service message about the rejection of a suggested post.
    """

    suggested_post_message: Option[Message] = field(default=..., converter=From["Message | None"])
    """Optional. Message containing the suggested post. Note that the Message
    object in this field will not contain the reply_to_message field even if
    it itself is a reply."""

    comment: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Comment with which the post was declined."""


class SuggestedPostPaid(Model, kw_only=True):
    """Object `SuggestedPostPaid`, see the [documentation](https://core.telegram.org/bots/api#suggestedpostpaid).

    Describes a service message about a successful payment for a suggested post.
    """

    currency: Literal[Currency.XTR, Currency.TON] = field()
    """Currency in which the payment was made. Currently, one of `XTR` for Telegram
    Stars or `TON` for TON grams."""

    suggested_post_message: Option[Message] = field(default=..., converter=From["Message | None"])
    """Optional. Message containing the suggested post. Note that the Message
    object in this field will not contain the reply_to_message field even if
    it itself is a reply."""

    amount: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The amount of the currency that was received by the channel in
    nanograms; for payments in TON grams only."""

    star_amount: Option[StarAmount] = field(default=..., converter=From["StarAmount | None"])
    """Optional. The amount of Telegram Stars that was received by the channel;
    for payments in Telegram Stars only."""


class SuggestedPostRefunded(Model, kw_only=True):
    """Object `SuggestedPostRefunded`, see the [documentation](https://core.telegram.org/bots/api#suggestedpostrefunded).

    Describes a service message about a payment refund for a suggested post.
    """

    suggested_post_message: Option[Message] = field(default=..., converter=From["Message | None"])
    """Optional. Message containing the suggested post. Note that the Message
    object in this field will not contain the reply_to_message field even if
    it itself is a reply."""

    reason: Literal["post_deleted", "payment_refunded"] = field(default="post_deleted")
    """Reason for the refund. Currently, one of `post_deleted` if the post was
    deleted within 24 hours of being posted or removed from scheduled messages
    without being posted, or `payment_refunded` if the payer refunded their
    payment."""


class PaidMessagesWaived(Model, kw_only=True):
    """Object `PaidMessagesWaived`, see the [documentation](https://core.telegram.org/bots/api#paidmessageswaived).

    Describes a service message about the sender of the message using a link of the other user, which allows sending messages to the user without paying Telegram Stars. Currently holds no information.
    """


class TonWalletTransfer(Model, kw_only=True):
    """Object `TonWalletTransfer`, see the [documentation](https://core.telegram.org/bots/api#tonwallettransfer).

    Describes a service message about a transfer with a TON wallet.
    """

    transaction_id: str = field()
    """Unique identifier of the transaction; may be empty if the transfer hasn't
    been sent yet."""

    peer_address: str = field()
    """Address of the transfer peer in the TON blockchain."""

    amount: str = field()
    """The amount of transferred cryptocurrency, in the smallest units of the
    cryptocurrency, as a decimal number; negative for outgoing transfers."""

    comment: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Comment added to the transfer; omitted if the comment is encrypted."""


class GiveawayCreated(Model, kw_only=True):
    """Object `GiveawayCreated`, see the [documentation](https://core.telegram.org/bots/api#giveawaycreated).

    This object represents a service message about the creation of a scheduled giveaway.
    """

    prize_star_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The number of Telegram Stars to be split between giveaway winners;
    for Telegram Star giveaways only."""


class Giveaway(Model, kw_only=True):
    """Object `Giveaway`, see the [documentation](https://core.telegram.org/bots/api#giveaway).

    This object represents a message about a scheduled giveaway.
    """

    chats: list[Chat] = field()
    """The list of chats which the user must join to participate in the giveaway."""

    winners_selection_date: datetime = field(converter=From[datetime | int])
    """Point in time (Unix timestamp) when winners of the giveaway will be selected."""

    winner_count: int = field()
    """The number of users which are supposed to be selected as winners of the giveaway."""

    only_new_members: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if only users who join the chats after the giveaway started
    should be eligible to win."""

    has_public_winners: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the list of giveaway winners will be visible to everyone."""

    prize_description: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Description of additional giveaway prize."""

    country_codes: Option[list[str]] = field(default=..., converter=From[list[str] | None])
    """Optional. A list of two-letter ISO 3166-1 alpha-2 country codes indicating
    the countries from which eligible users for the giveaway must come. If empty,
    then all users can participate in the giveaway. Users with a phone number
    that was bought on Fragment can always participate in giveaways."""

    prize_star_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The number of Telegram Stars to be split between giveaway winners;
    for Telegram Star giveaways only."""

    premium_subscription_month_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The number of months the Telegram Premium subscription won from
    the giveaway will be active for; for Telegram Premium giveaways only."""


class GiveawayWinners(Model, kw_only=True):
    """Object `GiveawayWinners`, see the [documentation](https://core.telegram.org/bots/api#giveawaywinners).

    This object represents a message about the completion of a giveaway with public winners.
    """

    chat: Chat = field()
    """The chat that created the giveaway."""

    giveaway_message_id: int = field()
    """Identifier of the message with the giveaway in the chat."""

    winners_selection_date: datetime = field(converter=From[datetime | int])
    """Point in time (Unix timestamp) when winners of the giveaway were selected."""

    winner_count: int = field()
    """Total number of winners in the giveaway."""

    winners: list[User] = field()
    """List of up to 100 winners of the giveaway."""

    additional_chat_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The number of other chats the user had to join in order to be eligible
    for the giveaway."""

    prize_star_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The number of Telegram Stars that were split between giveaway
    winners; for Telegram Star giveaways only."""

    premium_subscription_month_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The number of months the Telegram Premium subscription won from
    the giveaway will be active for; for Telegram Premium giveaways only."""

    unclaimed_prize_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Number of undistributed prizes."""

    only_new_members: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if only users who had joined the chats after the giveaway
    started were eligible to win."""

    was_refunded: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the giveaway was canceled because the payment for it
    was refunded."""

    prize_description: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Description of additional giveaway prize."""


class GiveawayCompleted(Model, kw_only=True):
    """Object `GiveawayCompleted`, see the [documentation](https://core.telegram.org/bots/api#giveawaycompleted).

    This object represents a service message about the completion of a giveaway without public winners.
    """

    winner_count: int = field()
    """Number of winners in the giveaway."""

    unclaimed_prize_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Number of undistributed prizes."""

    giveaway_message: Option[Message] = field(default=..., converter=From["Message | None"])
    """Optional. Message with the giveaway that was completed, if it wasn't deleted."""

    is_star_giveaway: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the giveaway is a Telegram Star giveaway. Otherwise,
    currently, the giveaway is a Telegram Premium giveaway."""


class LinkPreviewOptions(Model, kw_only=True):
    """Object `LinkPreviewOptions`, see the [documentation](https://core.telegram.org/bots/api#linkpreviewoptions).

    Describes the options used for link preview generation.
    """

    is_disabled: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the link preview is disabled."""

    url: Option[str] = field(default=..., converter=From[str | None])
    """Optional. URL to use for the link preview. If empty, then the first URL found
    in the message text will be used."""

    prefer_small_media: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the media in the link preview is supposed to be shrunk;
    ignored if the URL isn't explicitly specified or media size change isn't
    supported for the preview."""

    prefer_large_media: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the media in the link preview is supposed to be enlarged;
    ignored if the URL isn't explicitly specified or media size change isn't
    supported for the preview."""

    show_above_text: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the link preview must be shown above the message text;
    otherwise, the link preview will be shown below the message text."""


class SuggestedPostPrice(Model, kw_only=True):
    """Object `SuggestedPostPrice`, see the [documentation](https://core.telegram.org/bots/api#suggestedpostprice).

    Describes the price of a suggested post.
    """

    currency: Literal[Currency.XTR, Currency.TON] = field()
    """Currency in which the post will be paid. Currently, must be one of `XTR` for
    Telegram Stars or `TON` for TON grams."""

    amount: int = field()
    """The amount of the currency that will be paid for the post in the smallest units
    of the currency, i.e. Telegram Stars or nanograms. Currently, price in
    Telegram Stars must be between 5 and 100000, and price in nanograms must
    be between 10000000 and 10000000000000."""


class SuggestedPostInfo(Model, kw_only=True):
    """Object `SuggestedPostInfo`, see the [documentation](https://core.telegram.org/bots/api#suggestedpostinfo).

    Contains information about a suggested post.
    """

    state: Literal["pending", "approved", "declined"] = field(default="pending")
    """State of the suggested post. Currently, it can be one of `pending`, `approved`,
    `declined`."""

    price: Option[SuggestedPostPrice] = field(default=..., converter=From["SuggestedPostPrice | None"])
    """Optional. Proposed price of the post. If the field is omitted, then the post
    is unpaid."""

    send_date: Option[timedelta] = field(default=..., converter=From[timedelta | int | None])
    """Optional. Proposed send date of the post. If the field is omitted, then the
    post can be published at any time within 30 days at the sole discretion of
    the user or administrator who approves it."""


class SuggestedPostParameters(Model, kw_only=True):
    """Object `SuggestedPostParameters`, see the [documentation](https://core.telegram.org/bots/api#suggestedpostparameters).

    Contains parameters of a post that is being suggested by the bot.
    """

    price: Option[SuggestedPostPrice] = field(default=..., converter=From["SuggestedPostPrice | None"])
    """Optional. Proposed price for the post. If the field is omitted, then the
    post is unpaid."""

    send_date: Option[timedelta] = field(default=..., converter=From[timedelta | int | None])
    """Optional. Proposed send date of the post. If specified, then the date must
    be between 300 second and 2678400 seconds (30 days) in the future. If the
    field is omitted, then the post can be published at any time within 30 days
    at the sole discretion of the user who approves it."""


class DirectMessagesTopic(Model, kw_only=True):
    """Object `DirectMessagesTopic`, see the [documentation](https://core.telegram.org/bots/api#directmessagestopic).

    Describes a topic of a direct messages chat.
    """

    topic_id: int = field()
    """Unique identifier of the topic. This number may have more than 32 significant
    bits and some programming languages may have difficulty/silent defects
    in interpreting it. But it has at most 52 significant bits, so a 64-bit integer
    or double-precision float type are safe for storing this identifier."""

    user: Option[User] = field(default=..., converter=From["User | None"])
    """Optional. Information about the user that created the topic. Currently,
    it is always present."""


class UserProfilePhotos(Model, kw_only=True):
    """Object `UserProfilePhotos`, see the [documentation](https://core.telegram.org/bots/api#userprofilephotos).

    This object represent a user's profile pictures.
    """

    total_count: int = field()
    """Total number of profile pictures the target user has."""

    photos: list[list[PhotoSize]] = field()
    """Requested profile pictures (in up to 4 sizes each)."""


class UserProfileAudios(Model, kw_only=True):
    """Object `UserProfileAudios`, see the [documentation](https://core.telegram.org/bots/api#userprofileaudios).

    This object represents the audios displayed on a user's profile.
    """

    total_count: int = field()
    """Total number of profile audios for the target user."""

    audios: list[Audio] = field()
    """Requested profile audios."""


class File(Model, kw_only=True):
    """Object `File`, see the [documentation](https://core.telegram.org/bots/api#file).

    This object represents a file ready to be downloaded. The file can be downloaded via the link https://api.telegram.org/file/bot<token>/<file_path>. It is guaranteed that the link will be valid for at least 1 hour. When the link expires, a new one can be requested by calling getFile.
    """

    file_id: str = field()
    """Identifier for this file, which can be used to download or reuse the file."""

    file_unique_id: str = field()
    """Unique identifier for this file, which is supposed to be the same over time
    and for different bots. Can't be used to download or reuse the file."""

    file_size: Option[int] = field(default=..., converter=From[int | None])
    """Optional. File size in bytes. It can be bigger than 2^31 and some programming
    languages may have difficulty/silent defects in interpreting it. But
    it has at most 52 significant bits, so a signed 64-bit integer or double-precision
    float type are safe for storing this value."""

    file_path: Option[str] = field(default=..., converter=From[str | None])
    """Optional. File path. Use https://api.telegram.org/file/bot<token>/<file_path>
    to get the file."""


class WebAppInfo(Model, kw_only=True):
    """Object `WebAppInfo`, see the [documentation](https://core.telegram.org/bots/api#webappinfo).

    Describes a Web App.
    """

    url: str = field()
    """An HTTPS URL of a Web App to be opened with additional data as specified in
    Initializing Web Apps."""


class ReplyKeyboardMarkup(Model, kw_only=True):
    """Object `ReplyKeyboardMarkup`, see the [documentation](https://core.telegram.org/bots/api#replykeyboardmarkup).

    This object represents a custom keyboard with reply options (see Introduction to bots for details and examples). Not supported in channels and for messages sent on behalf of a business account.
    """

    keyboard: list[list[KeyboardButton]] = field()
    """Array of button rows, each represented by an Array of KeyboardButton objects."""

    is_persistent: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Requests clients to always show the keyboard when the regular
    keyboard is hidden. Defaults to False, in which case the custom keyboard
    can be hidden and opened with a keyboard icon."""

    resize_keyboard: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Requests clients to resize the keyboard vertically for optimal
    fit (e.g., make the keyboard smaller if there are just two rows of buttons).
    Defaults to False, in which case the custom keyboard is always of the same
    height as the app's standard keyboard."""

    one_time_keyboard: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Requests clients to hide the keyboard as soon as it's been used.
    The keyboard will still be available, but clients will automatically display
    the usual letter-keyboard in the chat - the user can press a special button
    in the input field to see the custom keyboard again. Defaults to False."""

    input_field_placeholder: Option[str] = field(default=..., converter=From[str | None])
    """Optional. The placeholder to be shown in the input field when the keyboard
    is active; 1-64 characters."""

    selective: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Use this parameter if you want to show the keyboard to specific
    users only. Targets: 1) users that are @mentioned in the text of the Message
    object; 2) if the bot's message is a reply to a message in the same chat and
    forum topic, sender of the original message. Example: A user requests to
    change the bot's language, bot replies to the request with a keyboard to
    select the new language. Other users in the group don't see the keyboard."""

    force_reply: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the reply interface must be shown to the user, as if
    they had manually selected the bot's message and tapped 'Reply'."""

    @magic_property
    def empty_markup(self) -> ReplyKeyboardRemove:
        """Empty keyboard to remove the custom keyboard."""
        return ReplyKeyboardRemove(remove_keyboard=True, selective=self.selective.unwrap_or_none())


class KeyboardButton(Model, kw_only=True):
    """Object `KeyboardButton`, see the [documentation](https://core.telegram.org/bots/api#keyboardbutton).

    This object represents one button of the reply keyboard. At most one of the fields other than text, icon_custom_emoji_id, and style must be used to specify the type of the button. For simple text buttons, String can be used instead of this object to specify the button text.
    """

    text: str = field()
    """Text of the button. If none of the fields other than text, icon_custom_emoji_id,
    and style are used, it will be sent as a message when the button is pressed."""

    icon_custom_emoji_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Unique identifier of the custom emoji shown before the text of
    the button. Can only be used by bots that purchased additional usernames
    on Fragment or in the messages directly sent by the bot to private, group
    and supergroup chats if the owner of the bot has a Telegram Premium subscription."""

    style: Option[KeyboardButtonStyle] = field(default=..., converter=From[KeyboardButtonStyle | None])
    """Optional. Style of the button. Must be one of `danger` (red), `success`
    (green) or `primary` (blue). If omitted, then an app-specific style is
    used."""

    request_users: Option[KeyboardButtonRequestUsers] = field(
        default=..., converter=From["KeyboardButtonRequestUsers | None"]
    )
    """Optional. If specified, pressing the button will open a list of suitable
    users. Identifiers of selected users will be sent to the bot in a `users_shared`
    service message. Available in private chats only."""

    request_chat: Option[KeyboardButtonRequestChat] = field(
        default=..., converter=From["KeyboardButtonRequestChat | None"]
    )
    """Optional. If specified, pressing the button will open a list of suitable
    chats. Tapping on a chat will send its identifier to the bot in a `chat_shared`
    service message. Available in private chats only."""

    request_managed_bot: Option[KeyboardButtonRequestManagedBot] = field(
        default=..., converter=From["KeyboardButtonRequestManagedBot | None"]
    )
    """Optional. If specified, pressing the button will ask the user to create
    and share a bot that will be managed by the current bot. Available for bots
    that enabled management of other bots in the @BotFather Mini App or using
    the parameter can_manage_bots of the method setMySettings. Available
    in private chats only."""

    request_contact: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. If True, the user's phone number will be sent as a contact when
    the button is pressed. Available in private chats only."""

    request_location: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. If True, the user's current location will be sent when the button
    is pressed. Available in private chats only."""

    request_poll: Option[KeyboardButtonPollType] = field(default=..., converter=From["KeyboardButtonPollType | None"])
    """Optional. If specified, the user will be asked to create a poll and send it
    to the bot when the button is pressed. Available in private chats only."""

    web_app: Option[WebAppInfo] = field(default=..., converter=From["WebAppInfo | None"])
    """Optional. If specified, the described Web App will be launched when the
    button is pressed. The Web App will be able to send a `web_app_data` service
    message. Available in private chats only."""


class KeyboardButtonRequestUsers(Model, kw_only=True):
    """Object `KeyboardButtonRequestUsers`, see the [documentation](https://core.telegram.org/bots/api#keyboardbuttonrequestusers).

    This object defines the criteria used to request suitable users. Information about the selected users will be shared with the bot when the corresponding button is pressed. More about requesting users: https://core.telegram.org/bots/features#chat-and-user-selection
    """

    request_id: int = field()
    """Signed 32-bit identifier of the request that will be received back in the
    UsersShared object. Must be unique within the message."""

    user_is_bot: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True to request bots, pass False to request regular users.
    If not specified, no additional restrictions are applied."""

    user_is_premium: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True to request premium users, pass False to request non-premium
    users. If not specified, no additional restrictions are applied."""

    max_quantity: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The maximum number of users to be selected; 1-10. Defaults to
    1."""

    request_name: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True to request the users' first and last names."""

    request_username: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True to request the users' usernames."""

    request_photo: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True to request the users' photos."""


class KeyboardButtonRequestChat(Model, kw_only=True):
    """Object `KeyboardButtonRequestChat`, see the [documentation](https://core.telegram.org/bots/api#keyboardbuttonrequestchat).

    This object defines the criteria used to request a suitable chat. Information about the selected chat will be shared with the bot when the corresponding button is pressed. The bot will be granted requested rights in the chat if appropriate. More about requesting chats: https://core.telegram.org/bots/features#chat-and-user-selection.
    """

    request_id: int = field()
    """Signed 32-bit identifier of the request, which will be received back in
    the ChatShared object. Must be unique within the message."""

    chat_is_channel: bool = field()
    """Pass True to request a channel chat, pass False to request a group or a supergroup
    chat."""

    chat_is_forum: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True to request a forum supergroup, pass False to request
    a non-forum chat. If not specified, no additional restrictions are applied."""

    chat_has_username: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True to request a supergroup or a channel with a username,
    pass False to request a chat without a username. If not specified, no additional
    restrictions are applied."""

    chat_is_created: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True to request a chat owned by the user. Otherwise, no additional
    restrictions are applied."""

    user_administrator_rights: Option[ChatAdministratorRights] = field(
        default=..., converter=From["ChatAdministratorRights | None"]
    )
    """Optional. A JSON-serialized object listing the required administrator
    rights of the user in the chat. The rights must be a superset of bot_administrator_rights.
    If not specified, no additional restrictions are applied."""

    bot_administrator_rights: Option[ChatAdministratorRights] = field(
        default=..., converter=From["ChatAdministratorRights | None"]
    )
    """Optional. A JSON-serialized object listing the required administrator
    rights of the bot in the chat. The rights must be a subset of user_administrator_rights.
    If not specified, no additional restrictions are applied."""

    bot_is_member: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True to request a chat with the bot as a member. Otherwise,
    no additional restrictions are applied."""

    request_title: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True to request the chat's title."""

    request_username: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True to request the chat's username."""

    request_photo: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True to request the chat's photo."""


class KeyboardButtonRequestManagedBot(Model, kw_only=True):
    """Object `KeyboardButtonRequestManagedBot`, see the [documentation](https://core.telegram.org/bots/api#keyboardbuttonrequestmanagedbot).

    This object defines the parameters for the creation of a managed bot. Information about the created bot will be shared with the bot using the update managed_bot and a Message with the field managed_bot_created.
    """

    request_id: int = field()
    """Signed 32-bit identifier of the request. Must be unique within the message."""

    suggested_name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Suggested name for the bot."""

    suggested_username: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Suggested username for the bot. The username must end with `bot`.
    If the user creating the bot has a Telegram Premium subscription, then the
    username can also end with `agent`, `ai`, `app`, `game`, or `gay`; in this
    case, the username will be assigned to the bot as a secondary username, and
    a regular username ending with `bot` will be assigned to the bot automatically."""


class KeyboardButtonPollType(Model, kw_only=True):
    """Object `KeyboardButtonPollType`, see the [documentation](https://core.telegram.org/bots/api#keyboardbuttonpolltype).

    This object represents type of a poll, which is allowed to be created and sent when the corresponding button is pressed.
    """

    type: Option[PollType] = field(default=..., converter=From[PollType | None])
    """Optional. If quiz is passed, the user will be allowed to create only polls
    in the quiz mode. If regular is passed, only regular polls will be allowed.
    Otherwise, the user will be allowed to create a poll of any type."""


class ReplyKeyboardRemove(Model, kw_only=True):
    """Object `ReplyKeyboardRemove`, see the [documentation](https://core.telegram.org/bots/api#replykeyboardremove).

    Upon receiving a message with this object, Telegram clients will remove the current custom keyboard and display the default letter-keyboard. By default, custom keyboards are displayed until a new keyboard is sent by a bot. An exception is made for one-time keyboards that are hidden immediately after the user presses a button (see ReplyKeyboardMarkup). Not supported in channels and for messages sent on behalf of a business account.
    """

    remove_keyboard: Literal[True] = field(default=True)
    """Requests clients to remove the custom keyboard (user will not be able to
    summon this keyboard; if you want to hide the keyboard from sight but keep
    it accessible, use one_time_keyboard in ReplyKeyboardMarkup)."""

    selective: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Use this parameter if you want to remove the keyboard for specific
    users only. Targets: 1) users that are @mentioned in the text of the Message
    object; 2) if the bot's message is a reply to a message in the same chat and
    forum topic, sender of the original message. Example: A user votes in a poll,
    bot returns confirmation message in reply to the vote and removes the keyboard
    for that user, while still showing the keyboard with poll options to users
    who haven't voted yet."""


class InlineKeyboardMarkup(Model, kw_only=True):
    """Object `InlineKeyboardMarkup`, see the [documentation](https://core.telegram.org/bots/api#inlinekeyboardmarkup).

    This object represents an inline keyboard that appears right next to the message it belongs to.
    """

    inline_keyboard: list[list[InlineKeyboardButton]] = field()
    """Array of button rows, each represented by an Array of InlineKeyboardButton
    objects."""

    force_reply: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the reply interface must be shown to the user, as if
    they had manually selected the bot's message and tapped 'Reply'. The value
    of the field can't be changed when the inline keyboard is edited."""


class InlineKeyboardButton(Model, kw_only=True):
    """Object `InlineKeyboardButton`, see the [documentation](https://core.telegram.org/bots/api#inlinekeyboardbutton).

    This object represents one button of an inline keyboard. Exactly one of the fields other than text, icon_custom_emoji_id, and style must be used to specify the type of the button.
    """

    text: str = field()
    """Label text on the button."""

    icon_custom_emoji_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Unique identifier of the custom emoji shown before the text of
    the button. Can only be used by bots that purchased additional usernames
    on Fragment or in the messages directly sent by the bot to private, group
    and supergroup chats if the owner of the bot has a Telegram Premium subscription."""

    style: Option[KeyboardButtonStyle] = field(default=..., converter=From[KeyboardButtonStyle | None])
    """Optional. Style of the button. Must be one of `danger` (red), `success`
    (green) or `primary` (blue). If omitted, then an app-specific style is
    used."""

    url: Option[str] = field(default=..., converter=From[str | None])
    """Optional. HTTP or tg:// URL to be opened when the button is pressed. Links
    tg://user?id=<user_id> can be used to mention a user by their identifier
    without using a username, if this is allowed by their privacy settings."""

    callback_data: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Data to be sent in a callback query to the bot when the button is
    pressed, 1-64 bytes."""

    web_app: Option[WebAppInfo] = field(default=..., converter=From["WebAppInfo | None"])
    """Optional. Description of the Web App that will be launched when the user
    presses the button. The Web App will be able to send an arbitrary message
    on behalf of the user using the method answerWebAppQuery. Available only
    in private chats between a user and the bot. Not supported for messages sent
    on behalf of a business account and ephemeral messages."""

    login_url: Option[LoginUrl] = field(default=..., converter=From["LoginUrl | None"])
    """Optional. An HTTPS URL used to automatically authorize the user. Can be
    used as a replacement for the Telegram Login Widget. Not supported for ephemeral
    messages."""

    switch_inline_query: Option[str] = field(default=..., converter=From[str | None])
    """Optional. If set, pressing the button will prompt the user to select one
    of their chats, open that chat and insert the bot's username and the specified
    inline query in the input field. May be empty, in which case just the bot's
    username will be inserted. Not supported for messages sent in channel direct
    messages chats and on behalf of a business account."""

    switch_inline_query_current_chat: Option[str] = field(default=..., converter=From[str | None])
    """Optional. If set, pressing the button will insert the bot's username and
    the specified inline query in the current chat's input field. May be empty,
    in which case only the bot's username will be inserted. This offers a quick
    way for the user to open your bot in inline mode in the same chat - good for selecting
    something from multiple options. Not supported in channels and for messages
    sent in channel direct messages chats and on behalf of a business account."""

    switch_inline_query_chosen_chat: Option[SwitchInlineQueryChosenChat] = field(
        default=..., converter=From["SwitchInlineQueryChosenChat | None"]
    )
    """Optional. If set, pressing the button will prompt the user to select one
    of their chats of the specified type, open that chat and insert the bot's
    username and the specified inline query in the input field. Not supported
    for messages sent in channel direct messages chats and on behalf of a business
    account."""

    copy_text: Option[CopyTextButton] = field(default=..., converter=From["CopyTextButton | None"])
    """Optional. Description of the button that copies the specified text to the
    clipboard."""

    callback_game: Option[CallbackGame] = field(default=..., converter=From["CallbackGame | None"])
    """Optional. Description of the game that will be launched when the user presses
    the button. NOTE: This type of button must always be the first button in the
    first row."""

    pay: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Specify True, to send a Pay button. Substrings `⭐` and `XTR` in
    the buttons's text will be replaced with a Telegram Star icon. NOTE: This
    type of button must always be the first button in the first row and can only
    be used in invoice messages."""

    disabled: Option[DisabledButton] = field(default=..., converter=From["DisabledButton | None"])
    """Optional. If set, then the button is disabled and does nothing."""


class LoginUrl(Model, kw_only=True):
    """Object `LoginUrl`, see the [documentation](https://core.telegram.org/bots/api#loginurl).

    This object represents a parameter of the inline keyboard button used to automatically authorize a user. It serves as a great replacement for the Telegram Login Widget when the user is coming from Telegram. All the user needs to do is tap/click a button and confirm that they want to log in:
    """

    url: str = field()
    """An HTTPS URL to be opened with user authorization data added to the query
    string when the button is pressed. If the user refuses to provide authorization
    data, the original URL without information about the user will be opened.
    The data added is the same as described in Receiving authorization data.
    NOTE: You must always check the hash of the received data to verify the authentication
    and the integrity of the data as described in Checking authorization."""

    forward_text: Option[str] = field(default=..., converter=From[str | None])
    """Optional. New text of the button in forwarded messages."""

    bot_username: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Username of a bot, which will be used for user authorization;
    not supported in RichMessageButton. See Setting up a bot for more details.
    If not specified, the current bot's username will be assumed. The url's
    domain must be the same as the domain linked with the bot. See Linking your
    domain to the bot for more details."""

    request_write_access: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True to request the permission for your bot to send messages
    to the user."""


class SwitchInlineQueryChosenChat(Model, kw_only=True):
    """Object `SwitchInlineQueryChosenChat`, see the [documentation](https://core.telegram.org/bots/api#switchinlinequerychosenchat).

    This object represents an inline button that switches the current user to inline mode in a chosen chat, with an optional default inline query.
    """

    query: Option[str] = field(default=..., converter=From[str | None])
    """Optional. The default inline query to be inserted in the input field. If
    left empty, only the bot's username will be inserted."""

    allow_user_chats: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if private chats with users can be chosen."""

    allow_bot_chats: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if private chats with bots can be chosen."""

    allow_group_chats: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if group and supergroup chats can be chosen."""

    allow_channel_chats: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if channel chats can be chosen."""


class CopyTextButton(Model, kw_only=True):
    """Object `CopyTextButton`, see the [documentation](https://core.telegram.org/bots/api#copytextbutton).

    This object represents an inline keyboard button that copies specified text to the clipboard.
    """

    text: str = field()
    """The text to be copied to the clipboard; 1-256 characters."""


class DisabledButton(Model, kw_only=True):
    """Object `DisabledButton`, see the [documentation](https://core.telegram.org/bots/api#disabledbutton).

    This object represents a disabled button which does nothing. Currently holds no information.
    """


class CallbackQuery(Model, kw_only=True):
    """Object `CallbackQuery`, see the [documentation](https://core.telegram.org/bots/api#callbackquery).

    This object represents an incoming callback query from a callback button in an inline keyboard or in a rich message. If the button that originated the query belongs to a message sent by the bot, the field message will be present, unless the field inline_message_id is used instead as specified by the parameter callback_query_mode of the method setMySettings. If the button belongs to a message sent via the bot (in inline mode), the field inline_message_id will be present. Exactly one of the fields data or game_short_name will be present.
    """

    id: str = field()
    """Unique identifier for this query."""

    from_: User = field()
    """Sender."""

    chat_instance: str = field()
    """Global identifier, uniquely corresponding to the chat to which the message
    with the callback button was sent. Useful for high scores in games."""

    message: Option[TypeAliases.AccessibleMessage] = field(
        default=..., converter=From["Message | InaccessibleMessage | None"]
    )
    """Optional. Message sent by the bot with the callback button that originated
    the query."""

    inline_message_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Identifier of the message sent via the bot in inline mode, that
    originated the query. Can also be present for messages sent by the bot, depending
    on the parameter callback_query_mode of the method setMySettings."""

    data: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Data associated with the callback button. Be aware that the message
    originated the query can contain no callback buttons with this data."""

    game_short_name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Short name of a Game to be returned, serves as the unique identifier
    for the game."""


class WidgetQueryTypeData(WidgetQueryType, kw_only=True):
    """Object `WidgetQueryTypeData`, see the [documentation](https://core.telegram.org/bots/api#widgetquerytypedata).

    The query contains data for the bot.
    """

    type: str = field()
    """Type of the query, always `data`."""

    wallet_card: Option[TonWalletCard] = field(default=..., converter=From["TonWalletCard | None"])
    """Optional. TON wallet card of the user who sent the query, if it was sent to
    the bot along with the query."""


class WidgetQueryTypeSignData(WidgetQueryType, kw_only=True):
    """Object `WidgetQueryTypeSignData`, see the [documentation](https://core.telegram.org/bots/api#widgetquerytypesigndata).

    The query contains data signed by a TON wallet of the user who sent the query. The data is signed for the domain bot<bot_id>, where <bot_id> is the identifier of the bot.
    """

    type: str = field()
    """Type of the query, always `sign_data`."""

    wallet: WidgetQueryWallet = field()
    """The wallet that signed the data."""

    sign_data: str = field()
    """JSON-serialized signed data."""


class WidgetQueryTypeSentTransaction(WidgetQueryType, kw_only=True):
    """Object `WidgetQueryTypeSentTransaction`, see the [documentation](https://core.telegram.org/bots/api#widgetquerytypesenttransaction).

    The query notifies the bot about a transaction sent from a TON wallet of the user who sent the query.
    """

    type: str = field()
    """Type of the query, always `sent_transaction`."""

    wallet: WidgetQueryWallet = field()
    """The wallet from which the transaction was sent."""

    msg_hash: str = field()
    """Value of msg_hash of the transaction."""


class WidgetQueryWallet(Model, kw_only=True):
    """Object `WidgetQueryWallet`, see the [documentation](https://core.telegram.org/bots/api#widgetquerywallet).

    This object describes a TON wallet of the user, which is used in a query from a widget.
    """

    address: str = field()
    """Address of the wallet."""

    amount: str = field()
    """Balance of the wallet, in the smallest units of the cryptocurrency, as a
    decimal number."""

    public_key: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Hex-encoded public key of the wallet; omitted if unknown."""

    state_init: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Base64-encoded serialized StateInit of the wallet contract;
    omitted if and only if public_key is omitted."""


class WidgetQuery(Model, kw_only=True):
    """Object `WidgetQuery`, see the [documentation](https://core.telegram.org/bots/api#widgetquery).

    This object represents an incoming query from a widget in a message sent by the bot or via the bot. Use answerWidgetQuery to answer the query. Each user can send at most 5 queries per 5 seconds to the bot from all its widgets.
    """

    id: str = field()
    """Unique identifier for this query."""

    from_: User = field()
    """Sender."""

    chat_instance: str = field()
    """Global identifier, uniquely corresponding to the chat to which the message
    with the widget was sent."""

    type: Sum[WidgetQueryTypeData, WidgetQueryTypeSignData, WidgetQueryTypeSentTransaction] = field(
        converter=From["WidgetQueryTypeData | WidgetQueryTypeSignData | WidgetQueryTypeSentTransaction"]
    )
    """Type of the query."""

    data: str = field()
    """Data of the query, 1-64 bytes."""

    chat: Option[Chat] = field(default=..., converter=From["Chat | None"])
    """Optional. Chat with the message containing the widget; omitted if the widget
    is in an inline message."""

    message_id: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Identifier of the message containing the widget; omitted if
    the widget is in an inline message."""

    inline_message_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Identifier of the inline message containing the widget."""

    chat_type: Option[str] = field(default=..., converter=From[str | None])
    """Optional. For widgets in inline messages, type of the chat to which the message
    was sent. Can be either `sender` for a private chat with the inline query
    sender, `private`, `group`, `supergroup`, or `channel`."""

    widget_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Unique identifier of the shared widget, which sent the query;
    omitted if the widget isn't shared."""


class SharedWidgetQuery(Model, kw_only=True):
    """Object `SharedWidgetQuery`, see the [documentation](https://core.telegram.org/bots/api#sharedwidgetquery).

    This object represents an incoming query from a forwarded message with a shared widget created by the bot. Use answerWidgetQuery to answer the query. Each user can send at most 5 queries per 5 seconds to the bot from all its widgets.
    """

    id: str = field()
    """Unique identifier for this query."""

    from_: User = field()
    """Sender."""

    type: Sum[WidgetQueryTypeData, WidgetQueryTypeSignData, WidgetQueryTypeSentTransaction] = field(
        converter=From["WidgetQueryTypeData | WidgetQueryTypeSignData | WidgetQueryTypeSentTransaction"]
    )
    """Type of the query."""

    data: str = field()
    """Data of the query, 1-64 bytes."""

    widget_id: str = field()
    """Unique identifier of the shared widget, which sent the query."""


class ForceReply(Model, kw_only=True):
    """Object `ForceReply`, see the [documentation](https://core.telegram.org/bots/api#forcereply).

    Upon receiving a message with this object, Telegram clients will display a reply interface to the user (act as if the user has selected the bot's message and tapped 'Reply'). This can be extremely useful if you want to create user-friendly step-by-step interfaces without having to sacrifice privacy mode. Not supported in channels and for messages sent on behalf of a user account.
    """

    force_reply: Literal[True] = field(default=True)
    """Shows reply interface to the user, as if they had manually selected the bot's
    message and tapped 'Reply'."""

    input_field_placeholder: Option[str] = field(default=..., converter=From[str | None])
    """Optional. The placeholder to be shown in the input field when the reply is
    active; 1-64 characters."""

    selective: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Use this parameter if you want to force reply from specific users
    only. Targets: 1) users that are @mentioned in the text of the Message object;
    2) if the bot's message is a reply to a message in the same chat and forum topic,
    sender of the original message."""


class Community(Model, kw_only=True):
    """Object `Community`, see the [documentation](https://core.telegram.org/bots/api#community).

    Represents a community (a group of chats).
    """

    id: int = field()
    """Unique identifier for this community. This number may have more than 32
    significant bits and some programming languages may have difficulty/silent
    defects in interpreting it. But it has at most 52 significant bits, so a signed
    64-bit integer or double-precision float type are safe for storing this
    identifier."""

    name: str = field()
    """Name of the community."""


class ChatPhoto(Model, kw_only=True):
    """Object `ChatPhoto`, see the [documentation](https://core.telegram.org/bots/api#chatphoto).

    This object represents a chat photo.
    """

    small_file_id: str = field()
    """File identifier of small (160x160) chat photo. This file_id can be used
    only for photo download and only for as long as the photo is not changed."""

    small_file_unique_id: str = field()
    """Unique file identifier of small (160x160) chat photo, which is supposed
    to be the same over time and for different bots. Can't be used to download
    or reuse the file."""

    big_file_id: str = field()
    """File identifier of big (640x640) chat photo. This file_id can be used only
    for photo download and only for as long as the photo is not changed."""

    big_file_unique_id: str = field()
    """Unique file identifier of big (640x640) chat photo, which is supposed to
    be the same over time and for different bots. Can't be used to download or
    reuse the file."""


class ChatInviteLink(Model, kw_only=True):
    """Object `ChatInviteLink`, see the [documentation](https://core.telegram.org/bots/api#chatinvitelink).

    Represents an invite link for a chat.
    """

    invite_link: str = field()
    """The invite link. If the link was created by another chat administrator,
    then the second part of the link will be replaced with `...`."""

    creator: User = field()
    """Creator of the link."""

    creates_join_request: bool = field()
    """True, if users joining the chat via the link need to be approved by chat administrators."""

    is_primary: bool = field()
    """True, if the link is primary."""

    is_revoked: bool = field()
    """True, if the link is revoked."""

    name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Invite link name."""

    expire_date: Option[datetime] = field(default=..., converter=From[datetime | int | None])
    """Optional. Point in time (Unix timestamp) when the link will expire or has
    been expired."""

    member_limit: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The maximum number of users that can be members of the chat simultaneously
    after joining the chat via this invite link; 1-99999."""

    pending_join_request_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Number of pending join requests created using this link."""

    subscription_period: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The number of seconds the subscription will be active for before
    the next payment."""

    subscription_price: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The amount of Telegram Stars a user must pay initially and after
    each subsequent subscription period to be a member of the chat using the
    link."""


class ChatAdministratorRights(Model, kw_only=True):
    """Object `ChatAdministratorRights`, see the [documentation](https://core.telegram.org/bots/api#chatadministratorrights).

    Represents the rights of an administrator in a chat.
    """

    is_anonymous: bool = field()
    """True, if the user's presence in the chat is hidden."""

    can_manage_chat: bool = field()
    """True, if the administrator can access the chat event log, get boost list,
    see hidden supergroup and channel members, report spam messages, ignore
    slow mode, and send messages to the chat without paying Telegram Stars.
    Implied by any other administrator privilege."""

    can_delete_messages: bool = field()
    """True, if the administrator can delete messages of other users."""

    can_manage_video_chats: bool = field()
    """True, if the administrator can manage video chats."""

    can_restrict_members: bool = field()
    """True, if the administrator can restrict, ban or unban chat members, or access
    supergroup statistics."""

    can_promote_members: bool = field()
    """True, if the administrator can add new administrators with a subset of their
    own privileges or demote administrators that they have promoted, directly
    or indirectly (promoted by administrators that were appointed by the user)."""

    can_change_info: bool = field()
    """True, if the user is allowed to change the chat title, photo and other settings."""

    can_invite_users: bool = field()
    """True, if the user is allowed to invite new users to the chat."""

    can_post_stories: bool = field()
    """True, if the administrator can post stories to the chat."""

    can_edit_stories: bool = field()
    """True, if the administrator can edit stories posted by other users, post
    stories to the chat page, pin chat stories, and access the chat's story archive."""

    can_delete_stories: bool = field()
    """True, if the administrator can delete stories posted by other users."""

    can_send_welcome_messages: bool = field()
    """True, if the administrator can manage chat welcome messages or directly
    send them in the case of bots."""

    can_post_messages: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the administrator can post messages in the channel,
    approve suggested posts, or access channel statistics; for channels only."""

    can_edit_messages: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the administrator can edit messages of other users and
    can pin messages; for channels only."""

    can_pin_messages: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the user is allowed to pin messages; for groups and supergroups
    only."""

    can_manage_topics: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the user is allowed to create, rename, close, and reopen
    forum topics; for supergroups only."""

    can_manage_direct_messages: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the administrator can manage direct messages of the
    channel and decline suggested posts; for channels only."""

    can_manage_tags: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the administrator can edit the tags of regular members;
    for groups and supergroups only."""


class ChatMemberUpdated(Model, kw_only=True):
    """Object `ChatMemberUpdated`, see the [documentation](https://core.telegram.org/bots/api#chatmemberupdated).

    This object represents changes in the status of a chat member.
    """

    chat: Chat = field()
    """Chat the user belongs to."""

    from_: User = field()
    """Performer of the action, which resulted in the change."""

    date: datetime = field(converter=From[datetime | int])
    """Date the change was done in Unix time."""

    old_chat_member: TypeAliases.ChatMember = field(
        converter=From[
            "ChatMemberOwner | ChatMemberAdministrator | ChatMemberMember | ChatMemberRestricted | ChatMemberLeft | ChatMemberBanned"
        ]
    )
    """Previous information about the chat member."""

    new_chat_member: TypeAliases.ChatMember = field(
        converter=From[
            "ChatMemberOwner | ChatMemberAdministrator | ChatMemberMember | ChatMemberRestricted | ChatMemberLeft | ChatMemberBanned"
        ]
    )
    """New information about the chat member."""

    invite_link: Option[ChatInviteLink] = field(default=..., converter=From["ChatInviteLink | None"])
    """Optional. Chat invite link, which was used by the user to join the chat; for
    joining by invite link events only."""

    via_join_request: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the user joined the chat after sending a direct join request
    without using an invite link and being approved by an administrator."""

    via_chat_folder_invite_link: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the user joined the chat via a chat folder invite link."""

    @magic_property
    def chat_id(self) -> int:
        """Alias `.chat_id` instead of `.chat.id`"""
        return self.chat.id


class ChatMemberOwner(ChatMember, kw_only=True):
    """Object `ChatMemberOwner`, see the [documentation](https://core.telegram.org/bots/api#chatmemberowner).

    Represents a chat member that owns the chat and has all administrator privileges.
    """

    user: User = field()
    """Information about the user."""

    is_anonymous: bool = field()
    """True, if the user's presence in the chat is hidden."""

    status: Literal["creator"] = field(default="creator")
    """The member's status in the chat, always `creator`."""

    custom_title: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Custom title for this user."""


class ChatMemberAdministrator(ChatMember, kw_only=True):
    """Object `ChatMemberAdministrator`, see the [documentation](https://core.telegram.org/bots/api#chatmemberadministrator).

    Represents a chat member that has some additional privileges.
    """

    user: User = field()
    """Information about the user."""

    can_be_edited: bool = field()
    """True, if the bot is allowed to edit administrator privileges of that user."""

    is_anonymous: bool = field()
    """True, if the user's presence in the chat is hidden."""

    can_manage_chat: bool = field()
    """True, if the administrator can access the chat event log, get boost list,
    see hidden supergroup and channel members, report spam messages, ignore
    slow mode, and send messages to the chat without paying Telegram Stars.
    Implied by any other administrator privilege."""

    can_delete_messages: bool = field()
    """True, if the administrator can delete messages of other users."""

    can_manage_video_chats: bool = field()
    """True, if the administrator can manage video chats."""

    can_restrict_members: bool = field()
    """True, if the administrator can restrict, ban or unban chat members, or access
    supergroup statistics."""

    can_promote_members: bool = field()
    """True, if the administrator can add new administrators with a subset of their
    own privileges or demote administrators that they have promoted, directly
    or indirectly (promoted by administrators that were appointed by the user)."""

    can_change_info: bool = field()
    """True, if the user is allowed to change the chat title, photo and other settings."""

    can_invite_users: bool = field()
    """True, if the user is allowed to invite new users to the chat."""

    can_post_stories: bool = field()
    """True, if the administrator can post stories to the chat."""

    can_edit_stories: bool = field()
    """True, if the administrator can edit stories posted by other users, post
    stories to the chat page, pin chat stories, and access the chat's story archive."""

    can_delete_stories: bool = field()
    """True, if the administrator can delete stories posted by other users."""

    can_send_welcome_messages: bool = field()
    """True, if the administrator can manage chat welcome messages or directly
    send them in the case of bots."""

    status: Literal["administrator"] = field(default="administrator")
    """The member's status in the chat, always `administrator`."""

    can_post_messages: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the administrator can post messages in the channel,
    approve suggested posts, or access channel statistics; for channels only."""

    can_edit_messages: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the administrator can edit messages of other users and
    can pin messages; for channels only."""

    can_pin_messages: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the user is allowed to pin messages; for groups and supergroups
    only."""

    can_manage_topics: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the user is allowed to create, rename, close, and reopen
    forum topics; for supergroups only."""

    can_manage_direct_messages: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the administrator can manage direct messages of the
    channel and decline suggested posts; for channels only."""

    can_manage_tags: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the administrator can edit the tags of regular members;
    for groups and supergroups only."""

    custom_title: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Custom title for this user."""


class ChatMemberMember(ChatMember, kw_only=True):
    """Object `ChatMemberMember`, see the [documentation](https://core.telegram.org/bots/api#chatmembermember).

    Represents a chat member that has no additional privileges or restrictions.
    """

    user: User = field()
    """Information about the user."""

    status: Literal["member"] = field(default="member")
    """The member's status in the chat, always `member`."""

    tag: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Tag of the member."""

    until_date: Option[datetime] = field(default=..., converter=From[datetime | int | None])
    """Optional. Date when the user's subscription will expire; Unix time."""


class ChatMemberRestricted(ChatMember, kw_only=True):
    """Object `ChatMemberRestricted`, see the [documentation](https://core.telegram.org/bots/api#chatmemberrestricted).

    Represents a chat member that is under certain restrictions in the chat. Supergroups only.
    """

    user: User = field()
    """Information about the user."""

    is_member: bool = field()
    """True, if the user is a member of the chat at the moment of the request."""

    can_send_messages: bool = field()
    """True, if the user is allowed to send text messages, rich messages, contacts,
    giveaways, giveaway winners, invoices, locations and venues."""

    can_send_audios: bool = field()
    """True, if the user is allowed to send audios."""

    can_send_documents: bool = field()
    """True, if the user is allowed to send documents."""

    can_send_photos: bool = field()
    """True, if the user is allowed to send photos."""

    can_send_videos: bool = field()
    """True, if the user is allowed to send videos."""

    can_send_video_notes: bool = field()
    """True, if the user is allowed to send video notes."""

    can_send_voice_notes: bool = field()
    """True, if the user is allowed to send voice notes."""

    can_send_polls: bool = field()
    """True, if the user is allowed to send polls and checklists."""

    can_send_other_messages: bool = field()
    """True, if the user is allowed to send animations, games, stickers, widgets
    and use inline bots."""

    can_add_web_page_previews: bool = field()
    """True, if the user is allowed to add web page previews to their messages."""

    can_react_to_messages: bool = field()
    """True, if the user is allowed to react to messages."""

    can_edit_tag: bool = field()
    """True, if the user is allowed to edit their own tag."""

    can_change_info: bool = field()
    """True, if the user is allowed to change the chat title, photo and other settings."""

    can_invite_users: bool = field()
    """True, if the user is allowed to invite new users to the chat."""

    can_pin_messages: bool = field()
    """True, if the user is allowed to pin messages."""

    can_manage_topics: bool = field()
    """True, if the user is allowed to create forum topics."""

    until_date: datetime = field(converter=From[datetime | int])
    """Date when restrictions will be lifted for this user; Unix time. If 0, then
    the user is restricted forever."""

    status: Literal["restricted"] = field(default="restricted")
    """The member's status in the chat, always `restricted`."""

    tag: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Tag of the member."""


class ChatMemberLeft(ChatMember, kw_only=True):
    """Object `ChatMemberLeft`, see the [documentation](https://core.telegram.org/bots/api#chatmemberleft).

    Represents a chat member that isn't currently a member of the chat, but may join it themselves.
    """

    user: User = field()
    """Information about the user."""

    status: Literal["left"] = field(default="left")
    """The member's status in the chat, always `left`."""


class ChatMemberBanned(ChatMember, kw_only=True):
    """Object `ChatMemberBanned`, see the [documentation](https://core.telegram.org/bots/api#chatmemberbanned).

    Represents a chat member that was banned in the chat and can't return to the chat or view chat messages.
    """

    user: User = field()
    """Information about the user."""

    until_date: datetime = field(converter=From[datetime | int])
    """Date when restrictions will be lifted for this user; Unix time. If 0, then
    the user is banned forever."""

    status: Literal["kicked"] = field(default="kicked")
    """The member's status in the chat, always `kicked`."""


class ChatJoinRequest(Model, kw_only=True):
    """Object `ChatJoinRequest`, see the [documentation](https://core.telegram.org/bots/api#chatjoinrequest).

    Represents a join request sent to a chat.
    """

    chat: Chat = field()
    """Chat to which the request was sent."""

    from_: User = field()
    """User that sent the join request."""

    user_chat_id: int = field()
    """Identifier of a private chat with the user who sent the join request. This
    number may have more than 32 significant bits and some programming languages
    may have difficulty/silent defects in interpreting it. But it has at most
    52 significant bits, so a 64-bit integer or double-precision float type
    are safe for storing this identifier. The bot can use this identifier for
    5 minutes to send messages until the join request is processed, assuming
    no other administrator contacted the user."""

    date: datetime = field(converter=From[datetime | int])
    """Date the request was sent in Unix time."""

    bio: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Bio of the user."""

    invite_link: Option[ChatInviteLink] = field(default=..., converter=From["ChatInviteLink | None"])
    """Optional. Chat invite link that was used by the user to send the join request."""

    query_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Identifier of the join request query; for bots assigned to process
    join requests only. If present, then the bot must call sendChatJoinRequestWebApp
    or directly call answerChatJoinRequestQuery within 10 seconds."""

    @magic_property
    def chat_id(self) -> int:
        """`chat_id` instead of `chat.id`."""
        return self.chat.id


class ChatPermissions(Model, kw_only=True):
    """Object `ChatPermissions`, see the [documentation](https://core.telegram.org/bots/api#chatpermissions).

    Describes actions that a non-administrator user is allowed to take in a chat.
    """

    can_send_messages: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the user is allowed to send text messages, rich messages,
    contacts, giveaways, giveaway winners, invoices, locations and venues."""

    can_send_audios: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the user is allowed to send audios."""

    can_send_documents: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the user is allowed to send documents."""

    can_send_photos: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the user is allowed to send photos."""

    can_send_videos: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the user is allowed to send videos."""

    can_send_video_notes: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the user is allowed to send video notes."""

    can_send_voice_notes: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the user is allowed to send voice notes."""

    can_send_polls: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the user is allowed to send polls and checklists."""

    can_send_other_messages: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the user is allowed to send animations, games, stickers,
    widgets and use inline bots."""

    can_add_web_page_previews: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the user is allowed to add web page previews to their messages."""

    can_react_to_messages: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the user is allowed to react to messages. If omitted,
    defaults to the value of can_send_messages."""

    can_edit_tag: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the user is allowed to edit their own tag. If omitted,
    defaults to the value of can_pin_messages."""

    can_change_info: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the user is allowed to change the chat title, photo and
    other settings. Ignored in public supergroups."""

    can_invite_users: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the user is allowed to invite new users to the chat."""

    can_pin_messages: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the user is allowed to pin messages. Ignored in public
    supergroups."""

    can_manage_topics: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the user is allowed to create forum topics. If omitted,
    defaults to the value of can_pin_messages."""


class Birthdate(Model, kw_only=True):
    """Object `Birthdate`, see the [documentation](https://core.telegram.org/bots/api#birthdate).

    Describes the birthdate of a user.
    """

    day: int = field()
    """Day of the user's birth; 1-31."""

    month: int = field()
    """Month of the user's birth; 1-12."""

    year: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Year of the user's birth."""

    @magic_property
    def is_birthday(self) -> bool:
        """True, if today is a user's birthday."""
        today = date.today()
        return today.month == self.month and today.day == self.day

    @magic_property
    def age(self) -> Option[int]:
        """Optional. Contains the user's age, if the user has a birth year specified."""
        return self.year.map(lambda year: date(year, self.month, self.day)).map(
            lambda bday: (today := date.today()).year - bday.year - ((today.month, today.day) < (bday.month, bday.day))
        )


class BusinessIntro(Model, kw_only=True):
    """Object `BusinessIntro`, see the [documentation](https://core.telegram.org/bots/api#businessintro).

    Contains information about the start page settings of a Telegram Business account.
    """

    title: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Title text of the business intro."""

    message: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Message text of the business intro."""

    sticker: Option[Sticker] = field(default=..., converter=From["Sticker | None"])
    """Optional. Sticker of the business intro."""


class BusinessLocation(Model, kw_only=True):
    """Object `BusinessLocation`, see the [documentation](https://core.telegram.org/bots/api#businesslocation).

    Contains information about the location of a Telegram Business account.
    """

    address: str = field()
    """Address of the business."""

    location: Option[Location] = field(default=..., converter=From["Location | None"])
    """Optional. Location of the business."""


class BusinessOpeningHoursInterval(Model, kw_only=True):
    """Object `BusinessOpeningHoursInterval`, see the [documentation](https://core.telegram.org/bots/api#businessopeninghoursinterval).

    Describes an interval of time during which a business is open.
    """

    opening_minute: int = field()
    """The minute's sequence number in a week, starting on Monday, marking the
    start of the time interval during which the business is open; 0 - 7 * 24 * 60."""

    closing_minute: int = field()
    """The minute's sequence number in a week, starting on Monday, marking the
    end of the time interval during which the business is open; 0 - 8 * 24 * 60."""


class BusinessOpeningHours(Model, kw_only=True):
    """Object `BusinessOpeningHours`, see the [documentation](https://core.telegram.org/bots/api#businessopeninghours).

    Describes the opening hours of a business.
    """

    time_zone_name: str = field()
    """Unique name of the time zone for which the opening hours are defined."""

    opening_hours: list[BusinessOpeningHoursInterval] = field()
    """List of time intervals describing business opening hours."""


class UserRating(Model, kw_only=True):
    """Object `UserRating`, see the [documentation](https://core.telegram.org/bots/api#userrating).

    This object describes the rating of a user based on their Telegram Star spendings.
    """

    level: int = field()
    """Current level of the user, indicating their reliability when purchasing
    digital goods and services. A higher level suggests a more trustworthy
    customer; a negative level is likely reason for concern."""

    rating: int = field()
    """Numerical value of the user's rating; the higher the rating, the better."""

    current_level_rating: int = field()
    """The rating value required to get the current level."""

    next_level_rating: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The rating value required to get to the next level; omitted if
    the maximum level was reached."""


class AreaPosition(Model, kw_only=True):
    """Object `AreaPosition`, see the [documentation](https://core.telegram.org/bots/api#areaposition).

    Describes the position of a rectangle area on a story media or a TON wallet card.
    """

    x_percentage: float = field()
    """The abscissa of the area's center, as a percentage of the media or the card
    width."""

    y_percentage: float = field()
    """The ordinate of the area's center, as a percentage of the media or the card
    height."""

    width_percentage: float = field()
    """The width of the area's rectangle, as a percentage of the media or the card
    width."""

    height_percentage: float = field()
    """The height of the area's rectangle, as a percentage of the media or the card
    height."""

    rotation_angle: float = field()
    """The clockwise rotation angle of the rectangle, in degrees; 0-360."""

    corner_radius_percentage: float = field()
    """The radius of the rectangle corner rounding, as a percentage of the media
    or the card width."""


class TonNft(Model, kw_only=True):
    """Object `TonNft`, see the [documentation](https://core.telegram.org/bots/api#tonnft).

    This object represents an NFT in the TON blockchain.
    """

    address: str = field()
    """Address of the NFT."""

    index: str = field()
    """Index of the NFT among all NFTs from the collection as a decimal number."""

    name: str = field()
    """Name of the NFT."""

    description: str = field()
    """Description of the NFT."""

    collection_address: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Address of the collection to which the NFT belongs; omitted if
    unknown."""

    attributes: Option[list[TonNftAttribute]] = field(default=..., converter=From[list["TonNftAttribute"] | None])
    """Optional. Attributes of the NFT."""

    gift: Option[UniqueGift] = field(default=..., converter=From["UniqueGift | None"])
    """Optional. The unique gift corresponding to the NFT."""


class TonNftAttribute(Model, kw_only=True):
    """Object `TonNftAttribute`, see the [documentation](https://core.telegram.org/bots/api#tonnftattribute).

    This object represents an attribute of an NFT in the TON blockchain.
    """

    trait_type: str = field()
    """Trait type of the attribute."""

    value: str = field()
    """Value of the attribute."""


class TonWalletCardSticker(Model, kw_only=True):
    """Object `TonWalletCardSticker`, see the [documentation](https://core.telegram.org/bots/api#tonwalletcardsticker).

    This object describes a sticker on a TON wallet card.
    """

    position: AreaPosition = field()
    """Position of the sticker on the card."""

    nft: TonNft = field()
    """The NFT shown as the sticker."""


class TonWalletCard(Model, kw_only=True):
    """Object `TonWalletCard`, see the [documentation](https://core.telegram.org/bots/api#tonwalletcard).

    This object describes a TON wallet card, which is shown on the profile page of a user to everyone.
    """

    address: str = field()
    """Address of the wallet."""

    amount: str = field()
    """Balance of the wallet, in the smallest units of the cryptocurrency, as a
    decimal number."""

    stickers: list[TonWalletCardSticker] = field()
    """Stickers placed on the card."""

    background_nft_address: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Address of the NFT of one of the stickers, whose colors must be
    used for the card background; omitted if the default background must be
    used."""


class EmojiTypeEmoji(EmojiType, kw_only=True):
    """Object `EmojiTypeEmoji`, see the [documentation](https://core.telegram.org/bots/api#emojitypeemoji).

    A regular emoji.
    """

    type: str = field()
    """Type of the emoji, always `emoji`."""

    emoji: str = field()
    """The emoji."""


class EmojiTypeCustomEmoji(EmojiType, kw_only=True):
    """Object `EmojiTypeCustomEmoji`, see the [documentation](https://core.telegram.org/bots/api#emojitypecustomemoji).

    A custom emoji.
    """

    type: str = field()
    """Type of the emoji, always `custom_emoji`."""

    custom_emoji_id: str = field()
    """Identifier of the custom emoji. Use getCustomEmojiStickers to get full
    information about the sticker."""


class ChatShareThemeEmoji(ChatShareTheme, kw_only=True):
    """Object `ChatShareThemeEmoji`, see the [documentation](https://core.telegram.org/bots/api#chatsharethemeemoji).

    The theme with emoji placed on a background.
    """

    type: str = field()
    """Type of the theme, always `emoji`."""

    emojis: list[Sum[EmojiTypeEmoji, EmojiTypeCustomEmoji]] = field(
        converter=From[list["EmojiTypeEmoji | EmojiTypeCustomEmoji"]]
    )
    """The emoji; 0-6 regular or custom emoji."""

    background_backdrop_id: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Identifier of the backdrop used as the background; omitted if
    the default background is used. Use getChatShareThemeBackdrops to get
    details about the backdrop."""


class ChatShareThemeUniqueGift(ChatShareTheme, kw_only=True):
    """Object `ChatShareThemeUniqueGift`, see the [documentation](https://core.telegram.org/bots/api#chatsharethemeuniquegift).

    The theme based on a unique gift owned by the user or the chat.
    """

    type: str = field()
    """Type of the theme, always `unique_gift`."""

    gift: UniqueGift = field()
    """The gift."""


class ChatShareThemeBackdrops(Model, kw_only=True):
    """Object `ChatShareThemeBackdrops`, see the [documentation](https://core.telegram.org/bots/api#chatsharethemebackdrops).

    This object contains a list of backdrops, which can be used as the background of a theme of the screen for sharing a link to a user or a chat.
    """

    backdrops: list[ChatShareThemeBackdrop] = field()
    """The list of backdrops."""


class ChatShareThemeBackdrop(Model, kw_only=True):
    """Object `ChatShareThemeBackdrop`, see the [documentation](https://core.telegram.org/bots/api#chatsharethemebackdrop).

    This object describes a backdrop, which can be used as the background of a theme of the screen for sharing a link to a user or a chat.
    """

    id: int = field()
    """Unique identifier of the backdrop."""

    name: str = field()
    """Name of the backdrop."""

    colors: UniqueGiftBackdropColors = field()
    """Colors of the backdrop."""


class LocationAddress(Model, kw_only=True):
    """Object `LocationAddress`, see the [documentation](https://core.telegram.org/bots/api#locationaddress).

    Describes the physical address of a location.
    """

    country_code: str = field()
    """The two-letter ISO 3166-1 alpha-2 country code of the country where the
    location is located."""

    state: Option[str] = field(default=..., converter=From[str | None])
    """Optional. State of the location."""

    city: Option[str] = field(default=..., converter=From[str | None])
    """Optional. City of the location."""

    street: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Street address of the location."""


class StoryAreaTypeLocation(StoryAreaType, kw_only=True):
    """Object `StoryAreaTypeLocation`, see the [documentation](https://core.telegram.org/bots/api#storyareatypelocation).

    Describes a story area pointing to a location. Currently, a story can have up to 10 location areas.
    """

    latitude: float = field()
    """Location latitude in degrees."""

    longitude: float = field()
    """Location longitude in degrees."""

    type: Literal["location"] = field(default="location")
    """Type of the area, always `location`."""

    address: Option[LocationAddress] = field(default=..., converter=From["LocationAddress | None"])
    """Optional. Address of the location."""


class StoryAreaTypeSuggestedReaction(StoryAreaType, kw_only=True):
    """Object `StoryAreaTypeSuggestedReaction`, see the [documentation](https://core.telegram.org/bots/api#storyareatypesuggestedreaction).

    Describes a story area pointing to a suggested reaction. Currently, a story can have up to 5 suggested reaction areas.
    """

    reaction_type: TypeAliases.Reaction = field(
        converter=From["ReactionTypeEmoji | ReactionTypeCustomEmoji | ReactionTypePaid"]
    )
    """Type of the reaction."""

    type: Literal["suggested_reaction"] = field(default="suggested_reaction")
    """Type of the area, always `suggested_reaction`."""

    is_dark: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the reaction area has a dark background."""

    is_flipped: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if reaction area corner is flipped."""


class StoryAreaTypeLink(StoryAreaType, kw_only=True):
    """Object `StoryAreaTypeLink`, see the [documentation](https://core.telegram.org/bots/api#storyareatypelink).

    Describes a story area pointing to an HTTP or tg:// link. Currently, a story can have up to 3 link areas.
    """

    url: str = field()
    """HTTP or tg:// URL to be opened when the area is clicked."""

    type: Literal["link"] = field(default="link")
    """Type of the area, always `link`."""


class StoryAreaTypeWeather(StoryAreaType, kw_only=True):
    """Object `StoryAreaTypeWeather`, see the [documentation](https://core.telegram.org/bots/api#storyareatypeweather).

    Describes a story area containing weather information. Currently, a story can have up to 3 weather areas.
    """

    temperature: float = field()
    """Temperature, in degree Celsius."""

    emoji: str = field()
    """Emoji representing the weather."""

    background_color: int = field()
    """A color of the area background in the ARGB format."""

    type: Literal["weather"] = field(default="weather")
    """Type of the area, always `weather`."""


class StoryAreaTypeUniqueGift(StoryAreaType, kw_only=True):
    """Object `StoryAreaTypeUniqueGift`, see the [documentation](https://core.telegram.org/bots/api#storyareatypeuniquegift).

    Describes a story area pointing to a unique gift. Currently, a story can have at most 1 unique gift area.
    """

    name: str = field()
    """Unique name of the gift."""

    type: Literal["unique_gift"] = field(default="unique_gift")
    """Type of the area, always `unique_gift`."""


class StoryArea(Model, kw_only=True):
    """Object `StoryArea`, see the [documentation](https://core.telegram.org/bots/api#storyarea).

    Describes a clickable area on a story media.
    """

    position: AreaPosition = field()
    """Position of the area."""

    type: Sum[
        StoryAreaTypeLocation,
        StoryAreaTypeSuggestedReaction,
        StoryAreaTypeLink,
        StoryAreaTypeWeather,
        StoryAreaTypeUniqueGift,
    ] = field(
        converter=From[
            "StoryAreaTypeLocation | StoryAreaTypeSuggestedReaction | StoryAreaTypeLink | StoryAreaTypeWeather | StoryAreaTypeUniqueGift"
        ]
    )
    """Type of the area."""


class ChatLocation(Model, kw_only=True):
    """Object `ChatLocation`, see the [documentation](https://core.telegram.org/bots/api#chatlocation).

    Represents a location to which a chat is connected.
    """

    location: Location = field()
    """The location to which the supergroup is connected. Can't be a live location."""

    address: str = field()
    """Location address; 1-64 characters, as defined by the chat owner."""


class ReactionTypeEmoji(ReactionType, kw_only=True):
    """Object `ReactionTypeEmoji`, see the [documentation](https://core.telegram.org/bots/api#reactiontypeemoji).

    The reaction is based on an emoji.
    """

    emoji: ReactionEmoji = field()
    """Reaction emoji. Currently, it can be one of `❤`, `👍`, `👎`, `🔥`, `🥰`, `👏`,
    `😁`, `🤔`, `🤯`, `😱`, `🤬`, `😢`, `🎉`, `🤩`, `🤮`, `💩`, `🙏`, `👌`, `🕊`, `🤡`, `🥱`,
    `🥴`, `😍`, `🐳`, `❤‍🔥`, `🌚`, `🌭`, `💯`, `🤣`, `⚡`, `🍌`, `🏆`, `💔`, `🤨`, `😐`, `🍓`,
    `🍾`, `💋`, `🖕`, `😈`, `😴`, `😭`, `🤓`, `👻`, `👨‍💻`, `👀`, `🎃`, `🙈`, `😇`, `😨`, `🤝`,
    `✍`, `🤗`, `🫡`, `🎅`, `🎄`, `☃`, `💅`, `🤪`, `🗿`, `🆒`, `💘`, `🙉`, `🦄`, `😘`, `💊`,
    `🙊`, `😎`, `👾`, `🤷‍♂`, `🤷`, `🤷‍♀`, `😡`."""

    type: Literal["emoji"] = field(default="emoji")
    """Type of the reaction, always `emoji`."""


class ReactionTypeCustomEmoji(ReactionType, kw_only=True):
    """Object `ReactionTypeCustomEmoji`, see the [documentation](https://core.telegram.org/bots/api#reactiontypecustomemoji).

    The reaction is based on a custom emoji.
    """

    custom_emoji_id: str = field()
    """Custom emoji identifier."""

    type: Literal["custom_emoji"] = field(default="custom_emoji")
    """Type of the reaction, always `custom_emoji`."""


class ReactionTypePaid(ReactionType, kw_only=True):
    """Object `ReactionTypePaid`, see the [documentation](https://core.telegram.org/bots/api#reactiontypepaid).

    The reaction is paid.
    """

    type: Literal["paid"] = field(default="paid")
    """Type of the reaction, always `paid`."""


class ReactionCount(Model, kw_only=True):
    """Object `ReactionCount`, see the [documentation](https://core.telegram.org/bots/api#reactioncount).

    Represents a reaction added to a message along with the number of times it was added.
    """

    type: TypeAliases.Reaction = field(converter=From["ReactionTypeEmoji | ReactionTypeCustomEmoji | ReactionTypePaid"])
    """Type of the reaction."""

    total_count: int = field()
    """Number of times the reaction was added."""


class MessageReactionUpdated(Model, kw_only=True):
    """Object `MessageReactionUpdated`, see the [documentation](https://core.telegram.org/bots/api#messagereactionupdated).

    This object represents a change of a reaction on a message performed by a user.
    """

    chat: Chat = field()
    """The chat containing the message the user reacted to."""

    message_id: int = field()
    """Unique identifier of the message inside the chat."""

    date: datetime = field(converter=From[datetime | int])
    """Date of the change in Unix time."""

    old_reaction: list[TypeAliases.Reaction] = field(
        converter=From[list["ReactionTypeEmoji | ReactionTypeCustomEmoji | ReactionTypePaid"]]
    )
    """Previous list of reaction types that were set by the user."""

    new_reaction: list[TypeAliases.Reaction] = field(
        converter=From[list["ReactionTypeEmoji | ReactionTypeCustomEmoji | ReactionTypePaid"]]
    )
    """New list of reaction types that have been set by the user."""

    user: Option[User] = field(default=..., converter=From["User | None"])
    """Optional. The user that changed the reaction, if the user isn't anonymous."""

    actor_chat: Option[Chat] = field(default=..., converter=From["Chat | None"])
    """Optional. The chat on behalf of which the reaction was changed, if the user
    is anonymous."""


class MessageReactionCountUpdated(Model, kw_only=True):
    """Object `MessageReactionCountUpdated`, see the [documentation](https://core.telegram.org/bots/api#messagereactioncountupdated).

    This object represents reaction changes on a message with anonymous reactions.
    """

    chat: Chat = field()
    """The chat containing the message."""

    message_id: int = field()
    """Unique message identifier inside the chat."""

    date: datetime = field(converter=From[datetime | int])
    """Date of the change in Unix time."""

    reactions: list[ReactionCount] = field()
    """List of reactions that are present on the message."""


class ForumTopic(Model, kw_only=True):
    """Object `ForumTopic`, see the [documentation](https://core.telegram.org/bots/api#forumtopic).

    This object represents a forum topic.
    """

    message_thread_id: int = field()
    """Unique identifier of the forum topic."""

    name: str = field()
    """Name of the topic."""

    icon_color: TopicIconColor = field()
    """Color of the topic icon in RGB format."""

    icon_custom_emoji_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Unique identifier of the custom emoji shown as the topic icon."""

    is_name_implicit: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the name of the topic wasn't specified explicitly by
    its creator and likely needs to be changed by the bot."""


class GiftBackground(Model, kw_only=True):
    """Object `GiftBackground`, see the [documentation](https://core.telegram.org/bots/api#giftbackground).

    This object describes the background of a gift.
    """

    center_color: int = field()
    """Center color of the background in RGB format."""

    edge_color: int = field()
    """Edge color of the background in RGB format."""

    text_color: int = field()
    """Text color of the background in RGB format."""


class Gift(Model, kw_only=True):
    """Object `Gift`, see the [documentation](https://core.telegram.org/bots/api#gift).

    This object represents a gift that can be sent by the bot.
    """

    id: str = field()
    """Unique identifier of the gift."""

    sticker: Sticker = field()
    """The sticker that represents the gift."""

    star_count: int = field()
    """The number of Telegram Stars that must be paid to send the sticker."""

    upgrade_star_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The number of Telegram Stars that must be paid to upgrade the gift
    to a unique one."""

    is_premium: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the gift can only be purchased by Telegram Premium subscribers."""

    has_colors: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the gift can be used (after being upgraded) to customize
    a user's appearance."""

    total_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The total number of gifts of this type that can be sent by all users;
    for limited gifts only."""

    remaining_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The number of remaining gifts of this type that can be sent by all
    users; for limited gifts only."""

    personal_total_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The total number of gifts of this type that can be sent by the bot;
    for limited gifts only."""

    personal_remaining_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The number of remaining gifts of this type that can be sent by the
    bot; for limited gifts only."""

    background: Option[GiftBackground] = field(default=..., converter=From["GiftBackground | None"])
    """Optional. Background of the gift."""

    unique_gift_variant_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The total number of different unique gifts that can be obtained
    by upgrading the gift."""

    publisher_chat: Option[Chat] = field(default=..., converter=From["Chat | None"])
    """Optional. Information about the chat that published the gift."""


class Gifts(Model, kw_only=True):
    """Object `Gifts`, see the [documentation](https://core.telegram.org/bots/api#gifts).

    This object represent a list of gifts.
    """

    gifts: list[Gift] = field()
    """The list of gifts."""


class UniqueGiftModel(Model, kw_only=True):
    """Object `UniqueGiftModel`, see the [documentation](https://core.telegram.org/bots/api#uniquegiftmodel).

    This object describes the model of a unique gift.
    """

    name: str = field()
    """Name of the model."""

    sticker: Sticker = field()
    """The sticker that represents the unique gift."""

    rarity_per_mille: int = field()
    """The number of unique gifts that receive this model for every 1000 gift upgrades.
    Always 0 for crafted gifts."""

    rarity: Option[UniqueGiftModelRarity] = field(default=..., converter=From[UniqueGiftModelRarity | None])
    """Optional. Rarity of the model if it is a crafted model. Currently, can be
    `uncommon`, `rare`, `epic`, or `legendary`."""


class UniqueGiftSymbol(Model, kw_only=True):
    """Object `UniqueGiftSymbol`, see the [documentation](https://core.telegram.org/bots/api#uniquegiftsymbol).

    This object describes the symbol shown on the pattern of a unique gift.
    """

    name: str = field()
    """Name of the symbol."""

    sticker: Sticker = field()
    """The sticker that represents the unique gift."""

    rarity_per_mille: int = field()
    """The number of unique gifts that receive this model for every 1000 gifts upgraded."""


class UniqueGiftBackdropColors(Model, kw_only=True):
    """Object `UniqueGiftBackdropColors`, see the [documentation](https://core.telegram.org/bots/api#uniquegiftbackdropcolors).

    This object describes the colors of the backdrop of a unique gift.
    """

    center_color: int = field()
    """The color in the center of the backdrop in RGB format."""

    edge_color: int = field()
    """The color on the edges of the backdrop in RGB format."""

    symbol_color: int = field()
    """The color to be applied to the symbol in RGB format."""

    text_color: int = field()
    """The color for the text on the backdrop in RGB format."""


class UniqueGiftBackdrop(Model, kw_only=True):
    """Object `UniqueGiftBackdrop`, see the [documentation](https://core.telegram.org/bots/api#uniquegiftbackdrop).

    This object describes the backdrop of a unique gift.
    """

    name: str = field()
    """Name of the backdrop."""

    colors: UniqueGiftBackdropColors = field()
    """Colors of the backdrop."""

    rarity_per_mille: int = field()
    """The number of unique gifts that receive this backdrop for every 1000 gifts
    upgraded."""


class UniqueGiftColors(Model, kw_only=True):
    """Object `UniqueGiftColors`, see the [documentation](https://core.telegram.org/bots/api#uniquegiftcolors).

    This object contains information about the color scheme for a user's name, message replies and link previews based on a unique gift.
    """

    model_custom_emoji_id: str = field()
    """Custom emoji identifier of the unique gift's model."""

    symbol_custom_emoji_id: str = field()
    """Custom emoji identifier of the unique gift's symbol."""

    light_theme_main_color: int = field()
    """Main color used in light themes; RGB format."""

    light_theme_other_colors: list[int] = field()
    """List of 1-3 additional colors used in light themes; RGB format."""

    dark_theme_main_color: int = field()
    """Main color used in dark themes; RGB format."""

    dark_theme_other_colors: list[int] = field()
    """List of 1-3 additional colors used in dark themes; RGB format."""


class UniqueGift(Model, kw_only=True):
    """Object `UniqueGift`, see the [documentation](https://core.telegram.org/bots/api#uniquegift).

    This object describes a unique gift that was upgraded from a regular gift.
    """

    gift_id: str = field()
    """Identifier of the regular gift from which the gift was upgraded."""

    base_name: str = field()
    """Human-readable name of the regular gift from which this unique gift was
    upgraded."""

    name: str = field()
    """Unique name of the gift. This name can be used in https://t.me/nft/... links
    and story areas."""

    number: int = field()
    """Unique number of the upgraded gift among gifts upgraded from the same regular
    gift."""

    model: UniqueGiftModel = field()
    """Model of the gift."""

    symbol: UniqueGiftSymbol = field()
    """Symbol of the gift."""

    backdrop: UniqueGiftBackdrop = field()
    """Backdrop of the gift."""

    is_premium: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the original regular gift was exclusively purchaseable
    by Telegram Premium subscribers."""

    is_burned: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the gift was used to craft another gift and isn't available
    anymore."""

    is_from_blockchain: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the gift is assigned from the TON blockchain and can't
    be resold or transferred in Telegram."""

    colors: Option[UniqueGiftColors] = field(default=..., converter=From["UniqueGiftColors | None"])
    """Optional. The color scheme that can be used by the gift's owner for the chat's
    name, replies to messages and link previews; for business account gifts
    and gifts that are currently on sale only."""

    publisher_chat: Option[Chat] = field(default=..., converter=From["Chat | None"])
    """Optional. Information about the chat that published the gift."""


class GiftInfo(Model, kw_only=True):
    """Object `GiftInfo`, see the [documentation](https://core.telegram.org/bots/api#giftinfo).

    Describes a service message about a regular gift that was sent or received.
    """

    gift: Gift = field()
    """Information about the gift."""

    owned_gift_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Unique identifier of the received gift for the bot; only present
    for gifts received on behalf of business accounts."""

    convert_star_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Number of Telegram Stars that can be claimed by the receiver by
    converting the gift; omitted if conversion to Telegram Stars is impossible."""

    prepaid_upgrade_star_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Number of Telegram Stars that were prepaid for the ability to
    upgrade the gift."""

    is_upgrade_separate: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the gift's upgrade was purchased after the gift was sent."""

    can_be_upgraded: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the gift can be upgraded to a unique gift."""

    text: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Text of the message that was added to the gift."""

    entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. Special entities that appear in the text."""

    is_private: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the sender and gift text are shown only to the gift receiver;
    otherwise, everyone will be able to see them."""

    unique_gift_number: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Unique number reserved for this gift when upgraded. See the number
    field in UniqueGift."""


class UniqueGiftInfo(Model, kw_only=True):
    """Object `UniqueGiftInfo`, see the [documentation](https://core.telegram.org/bots/api#uniquegiftinfo).

    Describes a service message about a unique gift that was sent or received.
    """

    gift: UniqueGift = field()
    """Information about the gift."""

    origin: UniqueGiftInfoOriginType = field(default=UniqueGiftInfoOriginType.UPGRADE)
    """Origin of the gift. Currently, either `upgrade` for gifts upgraded from
    regular gifts, `transfer` for gifts transferred from other users or channels,
    `resale` for gifts bought from other users, `gifted_upgrade` for upgrades
    purchased after the gift was sent, or `offer` for gifts bought or sold through
    gift purchase offers."""

    text: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Text of the message that was added to the gift."""

    entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. Special entities that appear in the text."""

    is_private: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the sender and gift text are shown only to the gift receiver;
    otherwise, everyone will be able to see them."""

    last_resale_currency: Option[Literal[Currency.XTR, Currency.TON]] = field(
        default=..., converter=From[Literal[Currency.XTR, Currency.TON] | None]
    )
    """Optional. For gifts bought from other users, the currency in which the payment
    for the gift was done. Currently, one of `XTR` for Telegram Stars or `TON`
    for TON grams."""

    last_resale_amount: Option[int] = field(default=..., converter=From[int | None])
    """Optional. For gifts bought from other users, the price paid for the gift
    in either Telegram Stars or nanograms."""

    owned_gift_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Unique identifier of the received gift for the bot; only present
    for gifts received on behalf of business accounts."""

    transfer_star_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Number of Telegram Stars that must be paid to transfer the gift;
    omitted if the bot cannot transfer the gift."""

    next_transfer_date: Option[datetime] = field(default=..., converter=From[datetime | int | None])
    """Optional. Point in time (Unix timestamp) when the gift can be transferred.
    If it is in the past, then the gift can be transferred now."""


class OwnedGiftRegular(OwnedGift, kw_only=True):
    """Object `OwnedGiftRegular`, see the [documentation](https://core.telegram.org/bots/api#ownedgiftregular).

    Describes a regular gift owned by a user or a chat.
    """

    gift: Gift = field()
    """Information about the regular gift."""

    send_date: datetime = field(converter=From[datetime | int])
    """Date the gift was sent in Unix time."""

    type: Literal["regular"] = field(default="regular")
    """Type of the gift, always `regular`."""

    owned_gift_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Unique identifier of the gift for the bot; for gifts received
    on behalf of business accounts only."""

    sender_user: Option[User] = field(default=..., converter=From["User | None"])
    """Optional. Sender of the gift if it is a known user."""

    text: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Text of the message that was added to the gift."""

    entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. Special entities that appear in the text."""

    is_private: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the sender and gift text are shown only to the gift receiver;
    otherwise, everyone will be able to see them."""

    is_saved: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the gift is displayed on the account's profile page;
    for gifts received on behalf of business accounts only."""

    can_be_upgraded: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the gift can be upgraded to a unique gift; for gifts received
    on behalf of business accounts only."""

    was_refunded: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the gift was refunded and isn't available anymore."""

    convert_star_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Number of Telegram Stars that can be claimed by the receiver instead
    of the gift; omitted if the gift cannot be converted to Telegram Stars; for
    gifts received on behalf of business accounts only."""

    prepaid_upgrade_star_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Number of Telegram Stars that were paid for the ability to upgrade
    the gift."""

    is_upgrade_separate: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the gift's upgrade was purchased after the gift was sent;
    for gifts received on behalf of business accounts only."""

    unique_gift_number: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Unique number reserved for this gift when upgraded. See the number
    field in UniqueGift."""


class OwnedGiftUnique(OwnedGift, kw_only=True):
    """Object `OwnedGiftUnique`, see the [documentation](https://core.telegram.org/bots/api#ownedgiftunique).

    Describes a unique gift received and owned by a user or a chat.
    """

    gift: UniqueGift = field()
    """Information about the unique gift."""

    send_date: datetime = field(converter=From[datetime | int])
    """Date the gift was sent in Unix time."""

    type: Literal["unique"] = field(default="unique")
    """Type of the gift, always `unique`."""

    owned_gift_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Unique identifier of the received gift for the bot; for gifts
    received on behalf of business accounts only."""

    sender_user: Option[User] = field(default=..., converter=From["User | None"])
    """Optional. Sender of the gift if it is a known user."""

    is_saved: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the gift is displayed on the account's profile page;
    for gifts received on behalf of business accounts only."""

    can_be_transferred: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the gift can be transferred to another owner; for gifts
    received on behalf of business accounts only."""

    transfer_star_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Number of Telegram Stars that must be paid to transfer the gift;
    omitted if the bot cannot transfer the gift."""

    next_transfer_date: Option[datetime] = field(default=..., converter=From[datetime | int | None])
    """Optional. Point in time (Unix timestamp) when the gift can be transferred.
    If it is in the past, then the gift can be transferred now."""


class OwnedGifts(Model, kw_only=True):
    """Object `OwnedGifts`, see the [documentation](https://core.telegram.org/bots/api#ownedgifts).

    Contains the list of gifts received and owned by a user or a chat.
    """

    total_count: int = field()
    """The total number of gifts owned by the user or the chat."""

    gifts: list[Sum[OwnedGiftRegular, OwnedGiftUnique]] = field(
        converter=From[list["OwnedGiftRegular | OwnedGiftUnique"]]
    )
    """The list of gifts."""

    next_offset: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Offset for the next request. If empty, then there are no more results."""


class BotAccessSettings(Model, kw_only=True):
    """Object `BotAccessSettings`, see the [documentation](https://core.telegram.org/bots/api#botaccesssettings).

    This object describes the access settings of a bot.
    """

    is_access_restricted: bool = field()
    """True, if only selected users can access the bot. The bot's owner can always
    access it."""

    added_users: Option[list[User]] = field(default=..., converter=From[list["User"] | None])
    """Optional. The list of other users who have access to the bot if the access
    is restricted."""


class AcceptedGiftTypes(Model, kw_only=True):
    """Object `AcceptedGiftTypes`, see the [documentation](https://core.telegram.org/bots/api#acceptedgifttypes).

    This object describes the types of gifts that can be gifted to a user or a chat.
    """

    unlimited_gifts: bool = field()
    """True, if unlimited regular gifts are accepted."""

    limited_gifts: bool = field()
    """True, if limited regular gifts are accepted."""

    unique_gifts: bool = field()
    """True, if unique gifts or gifts that can be upgraded to unique for free are
    accepted."""

    premium_subscription: bool = field()
    """True, if a Telegram Premium subscription is accepted."""

    gifts_from_channels: bool = field()
    """True, if transfers of unique gifts from channels are accepted."""


class StarAmount(Model, kw_only=True):
    """Object `StarAmount`, see the [documentation](https://core.telegram.org/bots/api#staramount).

    Describes an amount of Telegram Stars.
    """

    amount: int = field()
    """Integer amount of Telegram Stars, rounded to 0; can be negative."""

    nanostar_amount: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The number of 1/1000000000 shares of Telegram Stars; from -999999999
    to 999999999; can be negative if and only if amount is non-positive."""


class BotCommand(Model, kw_only=True):
    """Object `BotCommand`, see the [documentation](https://core.telegram.org/bots/api#botcommand).

    This object represents a bot command.
    """

    command: str = field()
    """Text of the command; 1-32 characters. Can contain only lowercase English
    letters, digits and underscores."""

    description: str = field()
    """Description of the command; 1-256 characters."""

    is_ephemeral: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the command sends an ephemeral message, which can be
    seen only by the sender of the message and the bot."""


class BotCommandScopeDefault(BotCommandScope, kw_only=True):
    """Object `BotCommandScopeDefault`, see the [documentation](https://core.telegram.org/bots/api#botcommandscopedefault).

    Represents the default scope of bot commands. Default commands are used if no commands with a narrower scope are specified for the user.
    """

    type: Literal["default"] = field(default="default")
    """Scope type, must be default."""


class BotCommandScopeAllPrivateChats(BotCommandScope, kw_only=True):
    """Object `BotCommandScopeAllPrivateChats`, see the [documentation](https://core.telegram.org/bots/api#botcommandscopeallprivatechats).

    Represents the scope of bot commands, covering all private chats.
    """

    type: Literal["all_private_chats"] = field(default="all_private_chats")
    """Scope type, must be all_private_chats."""


class BotCommandScopeAllGroupChats(BotCommandScope, kw_only=True):
    """Object `BotCommandScopeAllGroupChats`, see the [documentation](https://core.telegram.org/bots/api#botcommandscopeallgroupchats).

    Represents the scope of bot commands, covering all group and supergroup chats.
    """

    type: Literal["all_group_chats"] = field(default="all_group_chats")
    """Scope type, must be all_group_chats."""


class BotCommandScopeAllChatAdministrators(BotCommandScope, kw_only=True):
    """Object `BotCommandScopeAllChatAdministrators`, see the [documentation](https://core.telegram.org/bots/api#botcommandscopeallchatadministrators).

    Represents the scope of bot commands, covering all group and supergroup chat administrators.
    """

    type: Literal["all_chat_administrators"] = field(default="all_chat_administrators")
    """Scope type, must be all_chat_administrators."""


class BotCommandScopeChat(BotCommandScope, kw_only=True):
    """Object `BotCommandScopeChat`, see the [documentation](https://core.telegram.org/bots/api#botcommandscopechat).

    Represents the scope of bot commands, covering a specific chat.
    """

    chat_id: TypeAliases.ChatId = field(converter=From[int | str])
    """Unique identifier for the target chat or username of the target supergroup
    in the format @username. Channel direct messages chats and channel chats
    aren't supported."""

    type: Literal["chat"] = field(default="chat")
    """Scope type, must be chat."""


class BotCommandScopeChatAdministrators(BotCommandScope, kw_only=True):
    """Object `BotCommandScopeChatAdministrators`, see the [documentation](https://core.telegram.org/bots/api#botcommandscopechatadministrators).

    Represents the scope of bot commands, covering all administrators of a specific group or supergroup chat.
    """

    chat_id: TypeAliases.ChatId = field(converter=From[int | str])
    """Unique identifier for the target chat or username of the target supergroup
    in the format @username. Channel direct messages chats and channel chats
    aren't supported."""

    type: Literal["chat_administrators"] = field(default="chat_administrators")
    """Scope type, must be chat_administrators."""


class BotCommandScopeChatMember(BotCommandScope, kw_only=True):
    """Object `BotCommandScopeChatMember`, see the [documentation](https://core.telegram.org/bots/api#botcommandscopechatmember).

    Represents the scope of bot commands, covering a specific member of a group or supergroup chat.
    """

    chat_id: TypeAliases.ChatId = field(converter=From[int | str])
    """Unique identifier for the target chat or username of the target supergroup
    in the format @username. Channel direct messages chats and channel chats
    aren't supported."""

    user_id: int = field()
    """Unique identifier of the target user."""

    type: Literal["chat_member"] = field(default="chat_member")
    """Scope type, must be chat_member."""


class BotName(Model, kw_only=True):
    """Object `BotName`, see the [documentation](https://core.telegram.org/bots/api#botname).

    This object represents the bot's name.
    """

    name: str = field()
    """The bot's name."""


class BotDescription(Model, kw_only=True):
    """Object `BotDescription`, see the [documentation](https://core.telegram.org/bots/api#botdescription).

    This object represents the bot's description.
    """

    description: str = field()
    """The bot's description."""


class BotShortDescription(Model, kw_only=True):
    """Object `BotShortDescription`, see the [documentation](https://core.telegram.org/bots/api#botshortdescription).

    This object represents the bot's short description.
    """

    short_description: str = field()
    """The bot's short description."""


class MenuButtonCommands(MenuButton, kw_only=True):
    """Object `MenuButtonCommands`, see the [documentation](https://core.telegram.org/bots/api#menubuttoncommands).

    Represents a menu button, which opens the bot's list of commands.
    """

    type: Literal["commands"] = field(default="commands")
    """Type of the button, must be commands."""


class MenuButtonWebApp(MenuButton, kw_only=True):
    """Object `MenuButtonWebApp`, see the [documentation](https://core.telegram.org/bots/api#menubuttonwebapp).

    Represents a menu button, which launches a Web App.
    """

    text: str = field()
    """Text on the button."""

    web_app: WebAppInfo = field()
    """Description of the Web App that will be launched when the user presses the
    button. The Web App will be able to send an arbitrary message on behalf of
    the user using the method answerWebAppQuery. Alternatively, a t.me link
    to a Web App of the bot can be specified in the object instead of the Web App's
    URL, in which case the Web App will be opened as if the user pressed the link."""

    type: Literal["web_app"] = field(default="web_app")
    """Type of the button, must be web_app."""


class MenuButtonDefault(MenuButton, kw_only=True):
    """Object `MenuButtonDefault`, see the [documentation](https://core.telegram.org/bots/api#menubuttondefault).

    Describes that no specific value for the menu button was set.
    """

    type: Literal["default"] = field(default="default")
    """Type of the button, must be default."""


class ChatBoostSourcePremium(ChatBoostSource, kw_only=True):
    """Object `ChatBoostSourcePremium`, see the [documentation](https://core.telegram.org/bots/api#chatboostsourcepremium).

    The boost was obtained by subscribing to Telegram Premium or by gifting a Telegram Premium subscription to another user.
    """

    user: User = field()
    """User that boosted the chat."""

    source: Literal["premium"] = field(default="premium")
    """Source of the boost, always `premium`."""


class ChatBoostSourceGiftCode(ChatBoostSource, kw_only=True):
    """Object `ChatBoostSourceGiftCode`, see the [documentation](https://core.telegram.org/bots/api#chatboostsourcegiftcode).

    The boost was obtained by the creation of Telegram Premium gift codes to boost a chat. Each such code boosts the chat 4 times for the duration of the corresponding Telegram Premium subscription.
    """

    user: User = field()
    """User for which the gift code was created."""

    source: Literal["gift_code"] = field(default="gift_code")
    """Source of the boost, always `gift_code`."""


class ChatBoostSourceGiveaway(ChatBoostSource, kw_only=True):
    """Object `ChatBoostSourceGiveaway`, see the [documentation](https://core.telegram.org/bots/api#chatboostsourcegiveaway).

    The boost was obtained by the creation of a Telegram Premium or a Telegram Star giveaway. This boosts the chat 4 times for the duration of the corresponding Telegram Premium subscription for Telegram Premium giveaways and prize_star_count / 500 times for one year for Telegram Star giveaways.
    """

    giveaway_message_id: int = field()
    """Identifier of a message in the chat with the giveaway; the message could
    have been deleted already. May be 0 if the message isn't sent yet."""

    source: Literal["giveaway"] = field(default="giveaway")
    """Source of the boost, always `giveaway`."""

    user: Option[User] = field(default=..., converter=From["User | None"])
    """Optional. User that won the prize in the giveaway if any; for Telegram Premium
    giveaways only."""

    prize_star_count: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The number of Telegram Stars to be split between giveaway winners;
    for Telegram Star giveaways only."""

    is_unclaimed: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the giveaway was completed, but there was no user to win
    the prize."""


class ChatBoost(Model, kw_only=True):
    """Object `ChatBoost`, see the [documentation](https://core.telegram.org/bots/api#chatboost).

    This object contains information about a chat boost.
    """

    boost_id: str = field()
    """Unique identifier of the boost."""

    add_date: datetime = field(converter=From[datetime | int])
    """Point in time (Unix timestamp) when the chat was boosted."""

    expiration_date: datetime = field(converter=From[datetime | int])
    """Point in time (Unix timestamp) when the boost will automatically expire,
    unless the booster's Telegram Premium subscription is prolonged."""

    source: TypeAliases.ChatBoostSource = field(
        converter=From["ChatBoostSourcePremium | ChatBoostSourceGiftCode | ChatBoostSourceGiveaway"]
    )
    """Source of the added boost."""


class ChatBoostUpdated(Model, kw_only=True):
    """Object `ChatBoostUpdated`, see the [documentation](https://core.telegram.org/bots/api#chatboostupdated).

    This object represents a boost added to a chat or changed.
    """

    chat: Chat = field()
    """Chat which was boosted."""

    boost: ChatBoost = field()
    """Information about the chat boost."""


class ChatBoostRemoved(Model, kw_only=True):
    """Object `ChatBoostRemoved`, see the [documentation](https://core.telegram.org/bots/api#chatboostremoved).

    This object represents a boost removed from a chat.
    """

    chat: Chat = field()
    """Chat which was boosted."""

    boost_id: str = field()
    """Unique identifier of the boost."""

    remove_date: datetime = field(converter=From[datetime | int])
    """Point in time (Unix timestamp) when the boost was removed."""

    source: TypeAliases.ChatBoostSource = field(
        converter=From["ChatBoostSourcePremium | ChatBoostSourceGiftCode | ChatBoostSourceGiveaway"]
    )
    """Source of the removed boost."""


class ChatOwnerLeft(Model, kw_only=True):
    """Object `ChatOwnerLeft`, see the [documentation](https://core.telegram.org/bots/api#chatownerleft).

    Describes a service message about the chat owner leaving the chat.
    """

    new_owner: Option[User] = field(default=..., converter=From["User | None"])
    """Optional. The user who will become the new owner of the chat if the previous
    owner does not return to the chat."""


class ChatOwnerChanged(Model, kw_only=True):
    """Object `ChatOwnerChanged`, see the [documentation](https://core.telegram.org/bots/api#chatownerchanged).

    Describes a service message about an ownership change in the chat.
    """

    new_owner: User = field()
    """The new owner of the chat."""


class UserChatBoosts(Model, kw_only=True):
    """Object `UserChatBoosts`, see the [documentation](https://core.telegram.org/bots/api#userchatboosts).

    This object represents a list of boosts added to a chat by a user.
    """

    boosts: list[ChatBoost] = field()
    """The list of boosts added to the chat by the user."""


class BusinessBotRights(Model, kw_only=True):
    """Object `BusinessBotRights`, see the [documentation](https://core.telegram.org/bots/api#businessbotrights).

    Represents the rights of a business bot.
    """

    can_reply: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the bot can send and edit messages in the private chats
    that had incoming messages in the last 24 hours."""

    can_read_messages: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the bot can mark incoming private messages as read."""

    can_delete_sent_messages: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the bot can delete messages sent by the bot."""

    can_delete_all_messages: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the bot can delete all private messages in managed chats."""

    can_edit_name: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the bot can edit the first and last name of the business
    account."""

    can_edit_bio: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the bot can edit the bio of the business account."""

    can_edit_profile_photo: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the bot can edit the profile photo of the business account."""

    can_edit_username: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the bot can edit the username of the business account."""

    can_change_gift_settings: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the bot can change the privacy settings pertaining to
    gifts for the business account."""

    can_view_gifts_and_stars: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the bot can view gifts and the amount of Telegram Stars
    owned by the business account."""

    can_convert_gifts_to_stars: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the bot can convert regular gifts owned by the business
    account to Telegram Stars."""

    can_transfer_and_upgrade_gifts: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the bot can transfer and upgrade gifts owned by the business
    account."""

    can_transfer_stars: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the bot can transfer Telegram Stars received by the business
    account to its own account, or use them to upgrade and transfer gifts."""

    can_manage_stories: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the bot can post, edit and delete stories on behalf of
    the business account."""


class BusinessConnection(Model, kw_only=True):
    """Object `BusinessConnection`, see the [documentation](https://core.telegram.org/bots/api#businessconnection).

    Describes the connection of the bot with a business account.
    """

    id: str = field()
    """Unique identifier of the business connection."""

    user: User = field()
    """Business account user that created the business connection."""

    user_chat_id: int = field()
    """Identifier of a private chat with the user who created the business connection.
    This number may have more than 32 significant bits and some programming
    languages may have difficulty/silent defects in interpreting it. But
    it has at most 52 significant bits, so a 64-bit integer or double-precision
    float type are safe for storing this identifier."""

    date: datetime = field(converter=From[datetime | int])
    """Date the connection was established in Unix time."""

    is_enabled: bool = field()
    """True, if the connection is active."""

    rights: Option[BusinessBotRights] = field(default=..., converter=From["BusinessBotRights | None"])
    """Optional. Rights of the business bot."""


class BusinessMessagesDeleted(Model, kw_only=True):
    """Object `BusinessMessagesDeleted`, see the [documentation](https://core.telegram.org/bots/api#businessmessagesdeleted).

    This object is received when messages are deleted from a connected business account.
    """

    business_connection_id: str = field()
    """Unique identifier of the business connection."""

    chat: Chat = field()
    """Information about a chat in the business account. The bot may not have access
    to the chat or the corresponding user."""

    message_ids: list[int] = field()
    """The list of identifiers of deleted messages in the chat of the business account."""


class SentWebAppMessage(Model, kw_only=True):
    """Object `SentWebAppMessage`, see the [documentation](https://core.telegram.org/bots/api#sentwebappmessage).

    Describes an inline message sent by a Web App on behalf of a user.
    """

    inline_message_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Identifier of the sent inline message. Available only if there
    is an inline keyboard attached to the message."""


class SentGuestMessage(Model, kw_only=True):
    """Object `SentGuestMessage`, see the [documentation](https://core.telegram.org/bots/api#sentguestmessage).

    Describes an inline message sent by a guest bot.
    """

    inline_message_id: str = field()
    """Identifier of the sent inline message."""


class PreparedInlineMessage(Model, kw_only=True):
    """Object `PreparedInlineMessage`, see the [documentation](https://core.telegram.org/bots/api#preparedinlinemessage).

    Describes an inline message to be sent by a user of a Mini App.
    """

    id: str = field()
    """Unique identifier of the prepared message."""

    expiration_date: datetime = field(converter=From[datetime | int])
    """Expiration date of the prepared message, in Unix time. Expired prepared
    messages can no longer be used."""


class PreparedKeyboardButton(Model, kw_only=True):
    """Object `PreparedKeyboardButton`, see the [documentation](https://core.telegram.org/bots/api#preparedkeyboardbutton).

    Describes a keyboard button to be used by a user of a Mini App.
    """

    id: str = field()
    """Unique identifier of the keyboard button."""


class ResponseParameters(Model, kw_only=True):
    """Object `ResponseParameters`, see the [documentation](https://core.telegram.org/bots/api#responseparameters).

    Describes why a request was unsuccessful.
    """

    migrate_to_chat_id: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The group has been migrated to a supergroup with the specified
    identifier. This number may have more than 32 significant bits and some
    programming languages may have difficulty/silent defects in interpreting
    it. But it has at most 52 significant bits, so a signed 64-bit integer or double-precision
    float type are safe for storing this identifier."""

    retry_after: Option[int] = field(default=..., converter=From[int | None])
    """Optional. In case of exceeding flood control, the number of seconds left
    to wait before the request can be repeated."""


class InputMediaAnimation(InputPollMedia, InputPollOptionMedia, InputMedia, kw_only=True):
    """Object `InputMediaAnimation`, see the [documentation](https://core.telegram.org/bots/api#inputmediaanimation).

    Represents an animation file (GIF or H.264/MPEG-4 AVC video without sound) to be sent.
    """

    media: TypeAliases.InputFileSource = field(converter=From["str | InputFile"])
    """File to send. Pass a file_id to send a file that exists on the Telegram servers
    (recommended), pass an HTTP URL for Telegram to get a file from the Internet,
    or pass `attach://<file_attach_name>` to upload a new one using multipart/form-data
    under <file_attach_name> name. More information on Sending Files: https://core.telegram.org/bots/api#sending-files."""

    type: Literal["animation"] = field(default="animation")
    """Type of the media, must be animation."""

    thumbnail: Option[TypeAliases.InputFileSource] = field(default=..., converter=From["str | InputFile | None"])
    """Optional. Thumbnail of the file sent; can be ignored if thumbnail generation
    for the file is supported server-side. The thumbnail should be in JPEG format
    and less than 200 kB in size. A thumbnail's width and height should not exceed
    320. Ignored if the file is not uploaded using multipart/form-data. Thumbnails
    can't be reused and can be only uploaded as a new file, so you can pass `attach://<file_attach_name>`
    if the thumbnail was uploaded using multipart/form-data under <file_attach_name>.
    More information on Sending Files: https://core.telegram.org/bots/api#sending-files."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Caption of the animation to be sent, 0-1024 characters after
    entities parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the animation caption. See formatting
    options for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    show_caption_above_media: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the caption must be shown above the message media."""

    width: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Animation width."""

    height: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Animation height."""

    duration: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Animation duration in seconds."""

    has_spoiler: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the animation needs to be covered with a spoiler animation."""


class InputMediaAudio(InputPollMedia, InputMedia, kw_only=True):
    """Object `InputMediaAudio`, see the [documentation](https://core.telegram.org/bots/api#inputmediaaudio).

    Represents an audio file to be treated as music to be sent.
    """

    media: TypeAliases.InputFileSource = field(converter=From["str | InputFile"])
    """File to send. Pass a file_id to send a file that exists on the Telegram servers
    (recommended), pass an HTTP URL for Telegram to get a file from the Internet,
    or pass `attach://<file_attach_name>` to upload a new one using multipart/form-data
    under <file_attach_name> name. More information on Sending Files: https://core.telegram.org/bots/api#sending-files."""

    type: Literal["audio"] = field(default="audio")
    """Type of the media, must be audio."""

    thumbnail: Option[TypeAliases.InputFileSource] = field(default=..., converter=From["str | InputFile | None"])
    """Optional. Thumbnail of the file sent; can be ignored if thumbnail generation
    for the file is supported server-side. The thumbnail should be in JPEG format
    and less than 200 kB in size. A thumbnail's width and height should not exceed
    320. Ignored if the file is not uploaded using multipart/form-data. Thumbnails
    can't be reused and can be only uploaded as a new file, so you can pass `attach://<file_attach_name>`
    if the thumbnail was uploaded using multipart/form-data under <file_attach_name>.
    More information on Sending Files: https://core.telegram.org/bots/api#sending-files."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Caption of the audio to be sent, 0-1024 characters after entities
    parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the audio caption. See formatting
    options for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    duration: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Duration of the audio in seconds."""

    performer: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Performer of the audio."""

    title: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Title of the audio."""


class InputMediaDocument(InputPollMedia, InputMedia, kw_only=True):
    """Object `InputMediaDocument`, see the [documentation](https://core.telegram.org/bots/api#inputmediadocument).

    Represents a general file to be sent.
    """

    media: TypeAliases.InputFileSource = field(converter=From["str | InputFile"])
    """File to send. Pass a file_id to send a file that exists on the Telegram servers
    (recommended), pass an HTTP URL for Telegram to get a file from the Internet,
    or pass `attach://<file_attach_name>` to upload a new one using multipart/form-data
    under <file_attach_name> name. More information on Sending Files: https://core.telegram.org/bots/api#sending-files."""

    type: Literal["document"] = field(default="document")
    """Type of the media, must be document."""

    thumbnail: Option[TypeAliases.InputFileSource] = field(default=..., converter=From["str | InputFile | None"])
    """Optional. Thumbnail of the file sent; can be ignored if thumbnail generation
    for the file is supported server-side. The thumbnail should be in JPEG format
    and less than 200 kB in size. A thumbnail's width and height should not exceed
    320. Ignored if the file is not uploaded using multipart/form-data. Thumbnails
    can't be reused and can be only uploaded as a new file, so you can pass `attach://<file_attach_name>`
    if the thumbnail was uploaded using multipart/form-data under <file_attach_name>.
    More information on Sending Files: https://core.telegram.org/bots/api#sending-files."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Caption of the document to be sent, 0-1024 characters after entities
    parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the document caption. See formatting
    options for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    disable_content_type_detection: Option[Sum[bool, InputFile]] = field(
        default=..., converter=From["bool | InputFile | None"]
    )
    """Optional. Disables automatic server-side content type detection for
    files uploaded using multipart/form-data. Always True, if the document
    is sent as part of an album."""


class InputMediaLink(InputPollOptionMedia, kw_only=True):
    """Object `InputMediaLink`, see the [documentation](https://core.telegram.org/bots/api#inputmedialink).

    Represents an HTTP link to be sent.
    """

    url: str = field()
    """HTTP URL of the link."""

    type: Literal["link"] = field(default="link")
    """Type of the media, must be link."""


class InputMediaLivePhoto(InputPollMedia, InputPollOptionMedia, InputMedia, kw_only=True):
    """Object `InputMediaLivePhoto`, see the [documentation](https://core.telegram.org/bots/api#inputmedialivephoto).

    Represents a live photo to be sent.
    """

    media: TypeAliases.InputFileSource = field(converter=From["str | InputFile"])
    """Video of the live photo to send. Pass a file_id to send a file that exists on
    the Telegram servers (recommended) or pass `attach://<file_attach_name>`
    to upload a new one using multipart/form-data under <file_attach_name>
    name. More information on Sending Files: https://core.telegram.org/bots/api#sending-files.
    Sending live photos by a URL is currently unsupported."""

    photo: TypeAliases.InputFileSource = field(converter=From["str | InputFile"])
    """The static photo to send. Pass a file_id to send a file that exists on the Telegram
    servers (recommended) or pass `attach://<file_attach_name>` to upload
    a new one using multipart/form-data under <file_attach_name> name. More
    information on Sending Files: https://core.telegram.org/bots/api#sending-files.
    Sending live photos by a URL is currently unsupported."""

    type: Literal["live_photo"] = field(default="live_photo")
    """Type of the media, must be live_photo."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Caption of the live photo to be sent, 0-1024 characters after
    entities parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the live photo caption. See formatting
    options for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    show_caption_above_media: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the caption must be shown above the message media."""

    has_spoiler: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the live photo needs to be covered with a spoiler animation."""


class InputMediaLocation(InputPollMedia, InputPollOptionMedia, kw_only=True):
    """Object `InputMediaLocation`, see the [documentation](https://core.telegram.org/bots/api#inputmedialocation).

    Represents a location to be sent.
    """

    latitude: float = field()
    """Latitude of the location."""

    longitude: float = field()
    """Longitude of the location."""

    type: Literal["location"] = field(default="location")
    """Type of the media, must be location."""

    horizontal_accuracy: Option[float] = field(default=..., converter=From[float | None])
    """Optional. The radius of uncertainty for the location, measured in meters;
    0-1500."""


class InputMediaPhoto(InputPollMedia, InputPollOptionMedia, InputMedia, kw_only=True):
    """Object `InputMediaPhoto`, see the [documentation](https://core.telegram.org/bots/api#inputmediaphoto).

    Represents a photo to be sent.
    """

    media: TypeAliases.InputFileSource = field(converter=From["str | InputFile"])
    """File to send. Pass a file_id to send a file that exists on the Telegram servers
    (recommended), pass an HTTP URL for Telegram to get a file from the Internet,
    or pass `attach://<file_attach_name>` to upload a new one using multipart/form-data
    under <file_attach_name> name. More information on Sending Files: https://core.telegram.org/bots/api#sending-files."""

    type: Literal["photo"] = field(default="photo")
    """Type of the media, must be photo."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Caption of the photo to be sent, 0-1024 characters after entities
    parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the photo caption. See formatting
    options for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    show_caption_above_media: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the caption must be shown above the message media."""

    has_spoiler: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the photo needs to be covered with a spoiler animation."""


class InputMediaSticker(InputPollOptionMedia, kw_only=True):
    """Object `InputMediaSticker`, see the [documentation](https://core.telegram.org/bots/api#inputmediasticker).

    Represents a sticker file to be sent.
    """

    media: TypeAliases.InputFileSource = field(converter=From["str | InputFile"])
    """File to send. Pass a file_id to send a file that exists on the Telegram servers
    (recommended), pass an HTTP URL for Telegram to get a .WEBP sticker from
    the Internet, or pass `attach://<file_attach_name>` to upload a new .WEBP,
    .TGS, or .WEBM sticker using multipart/form-data under <file_attach_name>
    name. More information on Sending Files: https://core.telegram.org/bots/api#sending-files."""

    type: Literal["sticker"] = field(default="sticker")
    """Type of the media, must be sticker."""

    emoji: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Emoji associated with the sticker; only for just uploaded stickers."""


class InputMediaVenue(InputPollMedia, InputPollOptionMedia, kw_only=True):
    """Object `InputMediaVenue`, see the [documentation](https://core.telegram.org/bots/api#inputmediavenue).

    Represents a venue to be sent.
    """

    latitude: float = field()
    """Latitude of the location."""

    longitude: float = field()
    """Longitude of the location."""

    title: str = field()
    """Name of the venue."""

    address: str = field()
    """Address of the venue."""

    type: Literal["venue"] = field(default="venue")
    """Type of the media, must be venue."""

    foursquare_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Foursquare identifier of the venue."""

    foursquare_type: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Foursquare type of the venue, if known. (For example, `arts_entertainment/default`,
    `arts_entertainment/aquarium` or `food/icecream`.)."""

    google_place_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Google Places identifier of the venue."""

    google_place_type: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Google Places type of the venue. (See supported types.)."""


class InputMediaVideo(InputPollMedia, InputPollOptionMedia, InputMedia, kw_only=True):
    """Object `InputMediaVideo`, see the [documentation](https://core.telegram.org/bots/api#inputmediavideo).

    Represents a video to be sent.
    """

    media: TypeAliases.InputFileSource = field(converter=From["str | InputFile"])
    """File to send. Pass a file_id to send a file that exists on the Telegram servers
    (recommended), pass an HTTP URL for Telegram to get a file from the Internet,
    or pass `attach://<file_attach_name>` to upload a new one using multipart/form-data
    under <file_attach_name> name. More information on Sending Files: https://core.telegram.org/bots/api#sending-files."""

    type: Literal["video"] = field(default="video")
    """Type of the media, must be video."""

    thumbnail: Option[TypeAliases.InputFileSource] = field(default=..., converter=From["str | InputFile | None"])
    """Optional. Thumbnail of the file sent; can be ignored if thumbnail generation
    for the file is supported server-side. The thumbnail should be in JPEG format
    and less than 200 kB in size. A thumbnail's width and height should not exceed
    320. Ignored if the file is not uploaded using multipart/form-data. Thumbnails
    can't be reused and can be only uploaded as a new file, so you can pass `attach://<file_attach_name>`
    if the thumbnail was uploaded using multipart/form-data under <file_attach_name>.
    More information on Sending Files: https://core.telegram.org/bots/api#sending-files."""

    cover: Option[TypeAliases.InputFileSource] = field(default=..., converter=From["str | InputFile | None"])
    """Optional. Cover for the video in the message. Pass a file_id to send a file
    that exists on the Telegram servers (recommended), pass an HTTP URL for
    Telegram to get a file from the Internet, or pass `attach://<file_attach_name>`
    to upload a new one using multipart/form-data under <file_attach_name>
    name. More information on Sending Files: https://core.telegram.org/bots/api#sending-files."""

    start_timestamp: Option[timedelta] = field(default=..., converter=From[timedelta | int | None])
    """Optional. Start timestamp for the video in the message."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Caption of the video to be sent, 0-1024 characters after entities
    parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the video caption. See formatting
    options for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    show_caption_above_media: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the caption must be shown above the message media."""

    width: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Video width."""

    height: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Video height."""

    duration: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Video duration in seconds."""

    supports_streaming: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the uploaded video is suitable for streaming."""

    has_spoiler: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the video needs to be covered with a spoiler animation."""


class InputMediaVoiceNote(Model, kw_only=True):
    """Object `InputMediaVoiceNote`, see the [documentation](https://core.telegram.org/bots/api#inputmediavoicenote).

    Represents a voice message file to be sent.
    """

    media: Sum[str, InputFile] = field(converter=From["str | InputFile"])
    """File to send. Pass a file_id to send a file that exists on the Telegram servers
    (recommended), pass an HTTP URL for Telegram to get a file from the Internet,
    or pass `attach://<file_attach_name>` to upload a new one using multipart/form-data
    under <file_attach_name> name. More information on Sending Files: https://core.telegram.org/bots/api#sending-files."""

    type: Literal["voice_note"] = field(default="voice_note")
    """Type of the media, must be voice_note."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Caption of the voice message to be sent, 0-1024 characters after
    entities parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the voice message caption. See formatting
    options for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    duration: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Duration of the voice message in seconds."""


class InputPaidMediaLivePhoto(InputPaidMedia, kw_only=True):
    """Object `InputPaidMediaLivePhoto`, see the [documentation](https://core.telegram.org/bots/api#inputpaidmedialivephoto).

    The paid media to send is a live photo.
    """

    media: TypeAliases.InputFileSource = field(converter=From["str | InputFile"])
    """Video of the live photo to send. Pass a file_id to send a file that exists on
    the Telegram servers (recommended) or pass `attach://<file_attach_name>`
    to upload a new one using multipart/form-data under <file_attach_name>
    name. More information on Sending Files: https://core.telegram.org/bots/api#sending-files.
    Sending live photos by a URL is currently unsupported."""

    photo: TypeAliases.InputFileSource = field(converter=From["str | InputFile"])
    """The static photo to send. Pass a file_id to send a file that exists on the Telegram
    servers (recommended) or pass `attach://<file_attach_name>` to upload
    a new one using multipart/form-data under <file_attach_name> name. More
    information on Sending Files: https://core.telegram.org/bots/api#sending-files.
    Sending live photos by a URL is currently unsupported."""

    type: Literal["live_photo"] = field(default="live_photo")
    """Type of the media, must be live_photo."""


class InputPaidMediaPhoto(InputPaidMedia, kw_only=True):
    """Object `InputPaidMediaPhoto`, see the [documentation](https://core.telegram.org/bots/api#inputpaidmediaphoto).

    The paid media to send is a photo.
    """

    media: TypeAliases.InputFileSource = field(converter=From["str | InputFile"])
    """File to send. Pass a file_id to send a file that exists on the Telegram servers
    (recommended), pass an HTTP URL for Telegram to get a file from the Internet,
    or pass `attach://<file_attach_name>` to upload a new one using multipart/form-data
    under <file_attach_name> name. More information on Sending Files: https://core.telegram.org/bots/api#sending-files."""

    type: Literal["photo"] = field(default="photo")
    """Type of the media, must be photo."""


class InputPaidMediaVideo(InputPaidMedia, kw_only=True):
    """Object `InputPaidMediaVideo`, see the [documentation](https://core.telegram.org/bots/api#inputpaidmediavideo).

    The paid media to send is a video.
    """

    media: TypeAliases.InputFileSource = field(converter=From["str | InputFile"])
    """File to send. Pass a file_id to send a file that exists on the Telegram servers
    (recommended), pass an HTTP URL for Telegram to get a file from the Internet,
    or pass `attach://<file_attach_name>` to upload a new one using multipart/form-data
    under <file_attach_name> name. More information on Sending Files: https://core.telegram.org/bots/api#sending-files."""

    type: Literal["video"] = field(default="video")
    """Type of the media, must be video."""

    thumbnail: Option[TypeAliases.InputFileSource] = field(default=..., converter=From["str | InputFile | None"])
    """Optional. Thumbnail of the file sent; can be ignored if thumbnail generation
    for the file is supported server-side. The thumbnail should be in JPEG format
    and less than 200 kB in size. A thumbnail's width and height should not exceed
    320. Ignored if the file is not uploaded using multipart/form-data. Thumbnails
    can't be reused and can be only uploaded as a new file, so you can pass `attach://<file_attach_name>`
    if the thumbnail was uploaded using multipart/form-data under <file_attach_name>.
    More information on Sending Files: https://core.telegram.org/bots/api#sending-files."""

    cover: Option[TypeAliases.InputFileSource] = field(default=..., converter=From["str | InputFile | None"])
    """Optional. Cover for the video in the message. Pass a file_id to send a file
    that exists on the Telegram servers (recommended), pass an HTTP URL for
    Telegram to get a file from the Internet, or pass `attach://<file_attach_name>`
    to upload a new one using multipart/form-data under <file_attach_name>
    name. More information on Sending Files: https://core.telegram.org/bots/api#sending-files."""

    start_timestamp: Option[timedelta] = field(default=..., converter=From[timedelta | int | None])
    """Optional. Start timestamp for the video in the message."""

    width: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Video width."""

    height: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Video height."""

    duration: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Video duration in seconds."""

    supports_streaming: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the uploaded video is suitable for streaming."""


class InputProfilePhotoStatic(InputProfilePhoto, kw_only=True):
    """Object `InputProfilePhotoStatic`, see the [documentation](https://core.telegram.org/bots/api#inputprofilephotostatic).

    A static profile photo in the .JPG format.
    """

    photo: TypeAliases.InputFileSource = field(converter=From["str | InputFile"])
    """The static profile photo. Profile photos can't be reused and can only be
    uploaded as a new file, so you can pass `attach://<file_attach_name>`
    if the photo was uploaded using multipart/form-data under <file_attach_name>.
    More information on Sending Files: https://core.telegram.org/bots/api#sending-files."""

    type: Literal["static"] = field(default="static")
    """Type of the profile photo, must be static."""


class InputProfilePhotoAnimated(InputProfilePhoto, kw_only=True):
    """Object `InputProfilePhotoAnimated`, see the [documentation](https://core.telegram.org/bots/api#inputprofilephotoanimated).

    An animated profile photo in the MPEG4 format.
    """

    animation: TypeAliases.InputFileSource = field(converter=From["str | InputFile"])
    """The animated profile photo. Profile photos can't be reused and can only
    be uploaded as a new file, so you can pass `attach://<file_attach_name>`
    if the photo was uploaded using multipart/form-data under <file_attach_name>.
    More information on Sending Files: https://core.telegram.org/bots/api#sending-files."""

    type: Literal["animated"] = field(default="animated")
    """Type of the profile photo, must be animated."""

    main_frame_timestamp: Option[timedelta] = field(default=..., converter=From[timedelta | float | None])
    """Optional. Timestamp in seconds of the frame that will be used as the static
    profile photo. Defaults to 0.0."""


class InputStoryContentPhoto(InputStoryContent, kw_only=True):
    """Object `InputStoryContentPhoto`, see the [documentation](https://core.telegram.org/bots/api#inputstorycontentphoto).

    Describes a photo to post as a story.
    """

    photo: TypeAliases.InputFileSource = field(converter=From["str | InputFile"])
    """The photo to post as a story. The photo must be of the size 1080x1920 and must
    not exceed 10 MB. The photo can't be reused and can only be uploaded as a new
    file, so you can pass `attach://<file_attach_name>` if the photo was uploaded
    using multipart/form-data under <file_attach_name>. More information
    on Sending Files: https://core.telegram.org/bots/api#sending-files."""

    type: Literal["photo"] = field(default="photo")
    """Type of the content, must be photo."""


class InputStoryContentVideo(InputStoryContent, kw_only=True):
    """Object `InputStoryContentVideo`, see the [documentation](https://core.telegram.org/bots/api#inputstorycontentvideo).

    Describes a video to post as a story.
    """

    video: TypeAliases.InputFileSource = field(converter=From["str | InputFile"])
    """The video to post as a story. The video must be of the size 720x1280, streamable,
    encoded with H.265 codec, with key frames added each second in the MPEG4
    format, and must not exceed 30 MB. The video can't be reused and can only be
    uploaded as a new file, so you can pass `attach://<file_attach_name>`
    if the video was uploaded using multipart/form-data under <file_attach_name>.
    More information on Sending Files: https://core.telegram.org/bots/api#sending-files."""

    type: Literal["video"] = field(default="video")
    """Type of the content, must be video."""

    duration: Option[float] = field(default=..., converter=From[float | None])
    """Optional. Precise duration of the video in seconds; 0-60."""

    cover_frame_timestamp: Option[timedelta] = field(default=..., converter=From[timedelta | float | None])
    """Optional. Timestamp in seconds of the frame that will be used as the static
    cover for the story. Defaults to 0.0."""

    is_animation: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the video has no sound."""


class Sticker(Model, kw_only=True):
    """Object `Sticker`, see the [documentation](https://core.telegram.org/bots/api#sticker).

    This object represents a sticker.
    """

    file_id: str = field()
    """Identifier for this file, which can be used to download or reuse the file."""

    file_unique_id: str = field()
    """Unique identifier for this file, which is supposed to be the same over time
    and for different bots. Can't be used to download or reuse the file."""

    width: int = field()
    """Sticker width."""

    height: int = field()
    """Sticker height."""

    is_animated: bool = field()
    """True, if the sticker is animated."""

    is_video: bool = field()
    """True, if the sticker is a video sticker."""

    type: StickerSetStickerType = field(default=StickerSetStickerType.REGULAR)
    """Type of the sticker, currently one of `regular`, `mask`, `custom_emoji`.
    The type of the sticker is independent from its format, which is determined
    by the fields is_animated and is_video."""

    thumbnail: Option[PhotoSize] = field(default=..., converter=From["PhotoSize | None"])
    """Optional. Sticker thumbnail in the .WEBP or .JPG format."""

    emoji: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Emoji associated with the sticker."""

    set_name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Name of the sticker set to which the sticker belongs."""

    premium_animation: Option[File] = field(default=..., converter=From["File | None"])
    """Optional. For premium regular stickers, premium animation for the sticker."""

    mask_position: Option[MaskPosition] = field(default=..., converter=From["MaskPosition | None"])
    """Optional. For mask stickers, the position where the mask should be placed."""

    custom_emoji_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. For custom emoji stickers, unique identifier of the custom emoji."""

    needs_repainting: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the sticker must be repainted to a text color in messages,
    the color of the Telegram Premium badge in emoji status, white color on chat
    photos, or another appropriate color in other places."""

    file_size: Option[int] = field(default=..., converter=From[int | None])
    """Optional. File size in bytes."""


class StickerSet(Model, kw_only=True):
    """Object `StickerSet`, see the [documentation](https://core.telegram.org/bots/api#stickerset).

    This object represents a sticker set.
    """

    name: str = field()
    """Sticker set name."""

    title: str = field()
    """Sticker set title."""

    stickers: list[Sticker] = field()
    """List of all set stickers."""

    sticker_type: StickerSetStickerType = field(default=StickerSetStickerType.REGULAR)
    """Type of stickers in the set, currently one of `regular`, `mask`, `custom_emoji`."""

    thumbnail: Option[PhotoSize] = field(default=..., converter=From["PhotoSize | None"])
    """Optional. Sticker set thumbnail in the .WEBP, .TGS, or .WEBM format."""


class MaskPosition(Model, kw_only=True):
    """Object `MaskPosition`, see the [documentation](https://core.telegram.org/bots/api#maskposition).

    This object describes the position on faces where a mask should be placed by default.
    """

    x_shift: float = field()
    """Shift by X-axis measured in widths of the mask scaled to the face size, from
    left to right. For example, choosing -1.0 will place mask just to the left
    of the default mask position."""

    y_shift: float = field()
    """Shift by Y-axis measured in heights of the mask scaled to the face size, from
    top to bottom. For example, 1.0 will place the mask just below the default
    mask position."""

    scale: float = field()
    """Mask scaling coefficient. For example, 2.0 means double size."""

    point: MaskPositionPoint = field(default=MaskPositionPoint.FOREHEAD)
    """The part of the face relative to which the mask should be placed. One of `forehead`,
    `eyes`, `mouth`, or `chin`."""


class InputSticker(Model, kw_only=True):
    """Object `InputSticker`, see the [documentation](https://core.telegram.org/bots/api#inputsticker).

    This object describes a sticker to be added to a sticker set.
    """

    sticker: TypeAliases.InputFileSource = field(converter=From["str | InputFile"])
    """The added sticker. Pass a file_id as a String to send a file that already exists
    on the Telegram servers, pass an HTTP URL as a String for Telegram to get a
    file from the Internet, or pass `attach://<file_attach_name>` to upload
    a new file using multipart/form-data under <file_attach_name> name.
    Animated and video stickers can't be uploaded via HTTP URL. More information
    on Sending Files: https://core.telegram.org/bots/api#sending-files."""

    emoji_list: list[str] = field()
    """List of 1-20 emoji associated with the sticker."""

    format: StickerFormat = field(default=StickerFormat.STATIC)
    """Format of the added sticker, must be one of `static` for a .WEBP or .PNG image,
    `animated` for a .TGS animation, `video` for a .WEBM video."""

    mask_position: Option[MaskPosition] = field(default=..., converter=From["MaskPosition | None"])
    """Optional. Position where the mask should be placed on faces. For `mask`
    stickers only."""

    keywords: Option[list[str]] = field(default=..., converter=From[list[str] | None])
    """Optional. List of 0-20 search keywords for the sticker with total length
    of up to 64 characters. For `regular` and `custom_emoji` stickers only."""


class RichMessage(Model, kw_only=True):
    """Object `RichMessage`, see the [documentation](https://core.telegram.org/bots/api#richmessage).

    Rich formatted message.
    """

    blocks: list[TypeAliases.RichBlock] = field(
        converter=From[
            list[
                "RichBlockParagraph | RichBlockSectionHeading | RichBlockPreformatted | RichBlockFooter | RichBlockDivider | RichBlockMathematicalExpression | RichBlockAnchor | RichBlockList | RichBlockBlockQuotation | RichBlockExpandableBlockQuotation | RichBlockPullQuotation | RichBlockCollage | RichBlockSlideshow | RichBlockTable | RichBlockDetails | RichBlockMap | RichBlockButtons | RichBlockAnimation | RichBlockAudio | RichBlockDocument | RichBlockPhoto | RichBlockVideo | RichBlockVoiceNote | RichBlockThinking"
            ]
        ]
    )
    """Content of the message."""

    is_rtl: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the rich message must be shown right-to-left."""


class InputRichMessage(Model, kw_only=True):
    """Object `InputRichMessage`, see the [documentation](https://core.telegram.org/bots/api#inputrichmessage).

    Describes a rich message to be sent. Exactly one of the fields html, markdown, or blocks must be used.
    """

    blocks: Option[list[TypeAliases.InputRichBlock]] = field(
        default=...,
        converter=From[
            list[
                "InputRichBlockParagraph | InputRichBlockSectionHeading | InputRichBlockPreformatted | InputRichBlockFooter | InputRichBlockDivider | InputRichBlockMathematicalExpression | InputRichBlockAnchor | InputRichBlockList | InputRichBlockBlockQuotation | InputRichBlockExpandableBlockQuotation | InputRichBlockPullQuotation | InputRichBlockCollage | InputRichBlockSlideshow | InputRichBlockTable | InputRichBlockDetails | InputRichBlockMap | InputRichBlockButtons | InputRichBlockAnimation | InputRichBlockAudio | InputRichBlockDocument | InputRichBlockPhoto | InputRichBlockVideo | InputRichBlockVoiceNote | InputRichBlockThinking"
            ]
            | None
        ],
    )
    """Optional. Content of the rich message to send described as a list of blocks."""

    html: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Content of the rich message to send described using HTML formatting.
    See rich message formatting options for more details. Use media field to
    specify the media used in the message."""

    markdown: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Content of the rich message to send described using Markdown
    formatting. See rich message formatting options for more details. Use
    media field to specify the media used in the message."""

    media: Option[list[InputRichMessageMedia]] = field(
        default=..., converter=From[list["InputRichMessageMedia"] | None]
    )
    """Optional. List of media that are specified in the markdown or html fields
    using tg://photo?id=, tg://video?id=, tg://document?id=, and tg://audio?id=
    links."""

    is_rtl: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the rich message must be shown right-to-left."""

    skip_entity_detection: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True to skip automatic detection of entities (e.g., URLs,
    email addresses, username mentions, hashtags, cashtags, bot commands,
    or phone numbers) in the text."""


class InputRichMessageMedia(Model, kw_only=True):
    """Object `InputRichMessageMedia`, see the [documentation](https://core.telegram.org/bots/api#inputrichmessagemedia).

    Describes a media element embedded in an outgoing rich message.
    """

    id: str = field()
    """Unique identifier of the media used in a tg://photo?id=, tg://video?id=,
    tg://document?id=, or tg://audio?id= link. 1-64 characters, only A-Z,
    a-z, 0-9, _ and - are allowed."""

    media: Sum[
        InputMediaAnimation, InputMediaAudio, InputMediaDocument, InputMediaPhoto, InputMediaVideo, InputMediaVoiceNote
    ] = field(
        converter=From[
            "InputMediaAnimation | InputMediaAudio | InputMediaDocument | InputMediaPhoto | InputMediaVideo | InputMediaVoiceNote"
        ]
    )
    """The media to be sent. Everything except the media itself and its properties
    is ignored."""


class RichMessageButton(Model, kw_only=True):
    """Object `RichMessageButton`, see the [documentation](https://core.telegram.org/bots/api#richmessagebutton).

    This object represents a button in a RichMessage. Exactly one of the fields other than text and style must be used to specify the type of the button.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """Text of the button. May contain only plain text, RichTextCustomEmoji and
    RichTextDateTime entities."""

    style: Option[RichMessageButtonStyle] = field(default=..., converter=From[RichMessageButtonStyle | None])
    """Optional. Style of the button. Must be one of `danger`, `success`, `primary`,
    or `link` (the button is shown as a regular link without borders). Apps may
    use theme-specific colors for the button background and text based on the
    style. The style `link` is allowed only for callback buttons."""

    url: Option[str] = field(default=..., converter=From[str | None])
    """Optional. HTTP or tg:// URL to be opened when the button is pressed. Links
    tg://user?id=<user_id> can be used to mention a user by their identifier
    without using a username, if this is allowed by their privacy settings."""

    callback_data: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Data to be sent in a callback query to the bot when the button is
    pressed, 1-64 bytes."""

    web_app: Option[WebAppInfo] = field(default=..., converter=From["WebAppInfo | None"])
    """Optional. Description of the Web App that will be launched when the user
    presses the button. The Web App will be able to send an arbitrary message
    on behalf of the user using the method answerWebAppQuery. Available only
    in private chats between a user and the bot. Not supported for messages sent
    on behalf of a business account."""

    login_url: Option[LoginUrl] = field(default=..., converter=From["LoginUrl | None"])
    """Optional. An HTTPS URL used to automatically authorize the user. Can be
    used as a replacement for the Telegram Login Widget. Not supported for ephemeral
    messages."""

    switch_inline_query: Option[str] = field(default=..., converter=From[str | None])
    """Optional. If set, pressing the button will prompt the user to select one
    of their chats, open that chat and insert the bot's username and the specified
    inline query in the input field. May be empty, in which case just the bot's
    username will be inserted. Not supported for messages sent in channel direct
    messages chats and on behalf of a business account."""

    switch_inline_query_current_chat: Option[str] = field(default=..., converter=From[str | None])
    """Optional. If set, pressing the button will insert the bot's username and
    the specified inline query in the current chat's input field. May be empty,
    in which case only the bot's username will be inserted. Not supported in
    channels and for messages sent in channel direct messages chats and on behalf
    of a business account."""

    switch_inline_query_chosen_chat: Option[SwitchInlineQueryChosenChat] = field(
        default=..., converter=From["SwitchInlineQueryChosenChat | None"]
    )
    """Optional. If set, pressing the button will prompt the user to select one
    of their chats of the specified type, open that chat and insert the bot's
    username and the specified inline query in the input field. Not supported
    for messages sent in channel direct messages chats and on behalf of a business
    account."""

    copy_text: Option[CopyTextButton] = field(default=..., converter=From["CopyTextButton | None"])
    """Optional. A button that copies the specified text to the clipboard."""

    disabled: Option[DisabledButton] = field(default=..., converter=From["DisabledButton | None"])
    """Optional. If set, then the button is disabled and does nothing."""


class RichTextBold(RichText, kw_only=True):
    """Object `RichTextBold`, see the [documentation](https://core.telegram.org/bots/api#richtextbold).

    A bold text.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """The text."""

    type: Literal["bold"] = field(default="bold")
    """Type of the rich text, always `bold`."""


class RichTextItalic(RichText, kw_only=True):
    """Object `RichTextItalic`, see the [documentation](https://core.telegram.org/bots/api#richtextitalic).

    An italicized text.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """The text."""

    type: Literal["italic"] = field(default="italic")
    """Type of the rich text, always `italic`."""


class RichTextUnderline(RichText, kw_only=True):
    """Object `RichTextUnderline`, see the [documentation](https://core.telegram.org/bots/api#richtextunderline).

    An underlined text.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """The text."""

    type: Literal["underline"] = field(default="underline")
    """Type of the rich text, always `underline`."""


class RichTextStrikethrough(RichText, kw_only=True):
    """Object `RichTextStrikethrough`, see the [documentation](https://core.telegram.org/bots/api#richtextstrikethrough).

    A strikethrough text.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """The text."""

    type: Literal["strikethrough"] = field(default="strikethrough")
    """Type of the rich text, always `strikethrough`."""


class RichTextSpoiler(RichText, kw_only=True):
    """Object `RichTextSpoiler`, see the [documentation](https://core.telegram.org/bots/api#richtextspoiler).

    A text covered by a spoiler.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """The text."""

    type: Literal["spoiler"] = field(default="spoiler")
    """Type of the rich text, always `spoiler`."""


class RichTextDateTime(RichText, kw_only=True):
    """Object `RichTextDateTime`, see the [documentation](https://core.telegram.org/bots/api#richtextdatetime).

    Formatted date and time.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """The text."""

    unix_time: datetime = field(converter=From[datetime | int])
    """The Unix time associated with the entity."""

    date_time_format: str = field()
    """The string that defines the formatting of the date and time. See date-time
    entity formatting for more details."""

    type: Literal["date_time"] = field(default="date_time")
    """Type of the rich text, always `date_time`."""


class RichTextTextMention(RichText, kw_only=True):
    """Object `RichTextTextMention`, see the [documentation](https://core.telegram.org/bots/api#richtexttextmention).

    A mention of a Telegram user by their identifier.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """The text."""

    user: User = field()
    """The mentioned user."""

    type: Literal["text_mention"] = field(default="text_mention")
    """Type of the rich text, always `text_mention`."""


class RichTextSubscript(RichText, kw_only=True):
    """Object `RichTextSubscript`, see the [documentation](https://core.telegram.org/bots/api#richtextsubscript).

    A subscript text.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """The text."""

    type: Literal["subscript"] = field(default="subscript")
    """Type of the rich text, always `subscript`."""


class RichTextSuperscript(RichText, kw_only=True):
    """Object `RichTextSuperscript`, see the [documentation](https://core.telegram.org/bots/api#richtextsuperscript).

    A superscript text.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """The text."""

    type: Literal["superscript"] = field(default="superscript")
    """Type of the rich text, always `superscript`."""


class RichTextMarked(RichText, kw_only=True):
    """Object `RichTextMarked`, see the [documentation](https://core.telegram.org/bots/api#richtextmarked).

    A marked text.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """The text."""

    type: Literal["marked"] = field(default="marked")
    """Type of the rich text, always `marked`."""


class RichTextCode(RichText, kw_only=True):
    """Object `RichTextCode`, see the [documentation](https://core.telegram.org/bots/api#richtextcode).

    A monowidth text.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """The text."""

    type: Literal["code"] = field(default="code")
    """Type of the rich text, always `code`."""


class RichTextCustomEmoji(RichText, kw_only=True):
    """Object `RichTextCustomEmoji`, see the [documentation](https://core.telegram.org/bots/api#richtextcustomemoji).

    A custom emoji.
    """

    custom_emoji_id: str = field()
    """Unique identifier of the custom emoji. Use getCustomEmojiStickers to
    get full information about the sticker."""

    alternative_text: str = field()
    """Alternative emoji for the custom emoji."""

    type: Literal["custom_emoji"] = field(default="custom_emoji")
    """Type of the rich text, always `custom_emoji`."""


class RichTextMathematicalExpression(RichText, kw_only=True):
    """Object `RichTextMathematicalExpression`, see the [documentation](https://core.telegram.org/bots/api#richtextmathematicalexpression).

    A mathematical expression.
    """

    expression: str = field()
    """The expression in LaTeX format."""

    type: Literal["mathematical_expression"] = field(default="mathematical_expression")
    """Type of the rich text, always `mathematical_expression`."""


class RichTextUrl(RichText, kw_only=True):
    """Object `RichTextUrl`, see the [documentation](https://core.telegram.org/bots/api#richtexturl).

    A text with a link.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """The text."""

    url: str = field()
    """URL of the link."""

    type: Literal["url"] = field(default="url")
    """Type of the rich text, always `url`."""


class RichTextEmailAddress(RichText, kw_only=True):
    """Object `RichTextEmailAddress`, see the [documentation](https://core.telegram.org/bots/api#richtextemailaddress).

    A text with an email address.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """The text."""

    email_address: str = field()
    """The email address."""

    type: Literal["email_address"] = field(default="email_address")
    """Type of the rich text, always `email_address`."""


class RichTextPhoneNumber(RichText, kw_only=True):
    """Object `RichTextPhoneNumber`, see the [documentation](https://core.telegram.org/bots/api#richtextphonenumber).

    A text with a phone number.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """The text."""

    phone_number: str = field()
    """The phone number."""

    type: Literal["phone_number"] = field(default="phone_number")
    """Type of the rich text, always `phone_number`."""


class RichTextBankCardNumber(RichText, kw_only=True):
    """Object `RichTextBankCardNumber`, see the [documentation](https://core.telegram.org/bots/api#richtextbankcardnumber).

    A text with a bank card number.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """The text."""

    bank_card_number: str = field()
    """The bank card number."""

    type: Literal["bank_card_number"] = field(default="bank_card_number")
    """Type of the rich text, always `bank_card_number`."""


class RichTextTonAddress(RichText, kw_only=True):
    """Object `RichTextTonAddress`, see the [documentation](https://core.telegram.org/bots/api#richtexttonaddress).

    An address in the TON blockchain.
    """

    type: str = field()
    """Type of the rich text, always `ton_address`."""

    text: Sum[
        str,
        list[RichText],
        RichTextBold,
        RichTextItalic,
        RichTextUnderline,
        RichTextStrikethrough,
        RichTextSpoiler,
        RichTextDateTime,
        RichTextTextMention,
        RichTextSubscript,
        RichTextSuperscript,
        RichTextMarked,
        RichTextCode,
        RichTextCustomEmoji,
        RichTextMathematicalExpression,
        RichTextUrl,
        RichTextEmailAddress,
        RichTextPhoneNumber,
        RichTextBankCardNumber,
        RichTextTonAddress,
        RichTextMention,
        RichTextHashtag,
        RichTextCashtag,
        RichTextBotCommand,
        RichTextButton,
        RichTextAnchor,
        RichTextAnchorLink,
        RichTextReference,
        RichTextReferenceLink,
    ] = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """Text of the address."""

    address: str = field()
    """The address."""


class RichTextMention(RichText, kw_only=True):
    """Object `RichTextMention`, see the [documentation](https://core.telegram.org/bots/api#richtextmention).

    A mention by a username.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """The text."""

    username: str = field()
    """The username."""

    type: Literal["mention"] = field(default="mention")
    """Type of the rich text, always `mention`."""


class RichTextHashtag(RichText, kw_only=True):
    """Object `RichTextHashtag`, see the [documentation](https://core.telegram.org/bots/api#richtexthashtag).

    A hashtag.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """The text."""

    hashtag: str = field()
    """The hashtag."""

    type: Literal["hashtag"] = field(default="hashtag")
    """Type of the rich text, always `hashtag`."""


class RichTextCashtag(RichText, kw_only=True):
    """Object `RichTextCashtag`, see the [documentation](https://core.telegram.org/bots/api#richtextcashtag).

    A cashtag.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """The text."""

    cashtag: str = field()
    """The cashtag."""

    type: Literal["cashtag"] = field(default="cashtag")
    """Type of the rich text, always `cashtag`."""


class RichTextBotCommand(RichText, kw_only=True):
    """Object `RichTextBotCommand`, see the [documentation](https://core.telegram.org/bots/api#richtextbotcommand).

    A bot command.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """The text."""

    bot_command: str = field()
    """The bot command."""

    type: Literal["bot_command"] = field(default="bot_command")
    """Type of the rich text, always `bot_command`."""


class RichTextButton(RichText, kw_only=True):
    """Object `RichTextButton`, see the [documentation](https://core.telegram.org/bots/api#richtextbutton).

    A button.
    """

    button: RichMessageButton = field()
    """The button."""

    type: Literal["button"] = field(default="button")
    """Type of the rich text, always `button`."""


class RichTextAnchor(RichText, kw_only=True):
    """Object `RichTextAnchor`, see the [documentation](https://core.telegram.org/bots/api#richtextanchor).

    An anchor.
    """

    name: str = field()
    """The name of the anchor."""

    type: Literal["anchor"] = field(default="anchor")
    """Type of the rich text, always `anchor`."""


class RichTextAnchorLink(RichText, kw_only=True):
    """Object `RichTextAnchorLink`, see the [documentation](https://core.telegram.org/bots/api#richtextanchorlink).

    A link to an anchor.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """The link text."""

    anchor_name: str = field()
    """The name of the anchor. If the name is empty, then the link brings back to the
    top of the message."""

    type: Literal["anchor_link"] = field(default="anchor_link")
    """Type of the rich text, always `anchor_link`."""


class RichTextReference(RichText, kw_only=True):
    """Object `RichTextReference`, see the [documentation](https://core.telegram.org/bots/api#richtextreference).

    A reference.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """Text of the reference."""

    name: str = field()
    """The name of the reference."""

    type: Literal["reference"] = field(default="reference")
    """Type of the rich text, always `reference`."""


class RichTextReferenceLink(RichText, kw_only=True):
    """Object `RichTextReferenceLink`, see the [documentation](https://core.telegram.org/bots/api#richtextreferencelink).

    A link to a reference.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """The link text."""

    reference_name: str = field()
    """The name of the reference."""

    type: Literal["reference_link"] = field(default="reference_link")
    """Type of the rich text, always `reference_link`."""


class RichBlockCaption(Model, kw_only=True):
    """Object `RichBlockCaption`, see the [documentation](https://core.telegram.org/bots/api#richblockcaption).

    Caption of a rich formatted block.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """Block caption."""

    credit: Option[TypeAliases.RichText] = field(
        default=...,
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink | None"
        ],
    )
    """Optional. Block credit which corresponds to the HTML tag <cite>."""


class RichBlockTableCell(Model, kw_only=True):
    """Object `RichBlockTableCell`, see the [documentation](https://core.telegram.org/bots/api#richblocktablecell).

    Cell in a table.
    """

    align: HorizontalAlignment = field()
    """Horizontal cell content alignment. Currently, must be one of `left`, `center`,
    or `right`."""

    valign: VerticalAlignment = field()
    """Vertical cell content alignment. Currently, must be one of `top`, `middle`,
    or `bottom`."""

    text: Option[TypeAliases.RichText] = field(
        default=...,
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink | None"
        ],
    )
    """Optional. Text in the cell. If omitted, then the cell is invisible."""

    is_header: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the cell is a header cell."""

    colspan: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The number of columns the cell spans if it is bigger than 1."""

    rowspan: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The number of rows the cell spans if it is bigger than 1."""


class RichBlockListItem(Model, kw_only=True):
    """Object `RichBlockListItem`, see the [documentation](https://core.telegram.org/bots/api#richblocklistitem).

    An item of a list.
    """

    label: str = field()
    """Label of the item."""

    blocks: list[TypeAliases.RichBlock] = field(
        converter=From[
            list[
                "RichBlockParagraph | RichBlockSectionHeading | RichBlockPreformatted | RichBlockFooter | RichBlockDivider | RichBlockMathematicalExpression | RichBlockAnchor | RichBlockList | RichBlockBlockQuotation | RichBlockExpandableBlockQuotation | RichBlockPullQuotation | RichBlockCollage | RichBlockSlideshow | RichBlockTable | RichBlockDetails | RichBlockMap | RichBlockButtons | RichBlockAnimation | RichBlockAudio | RichBlockDocument | RichBlockPhoto | RichBlockVideo | RichBlockVoiceNote | RichBlockThinking"
            ]
        ]
    )
    """The content of the item."""

    has_checkbox: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the item has a checkbox."""

    is_checked: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the item has a checked checkbox."""

    value: Option[int] = field(default=..., converter=From[int | None])
    """Optional. For ordered lists, the numeric value of the item label."""

    type: Option[ListItemLabelType] = field(default=..., converter=From[ListItemLabelType | None])
    """Optional. For ordered lists, the type of the item label; must be one of `a`
    for lowercase letters, `A` for uppercase letters, `i` for lowercase Roman
    numerals, `I` for uppercase Roman numerals, or `1` for decimal numbers."""


class RichBlockParagraph(RichBlock, kw_only=True):
    """Object `RichBlockParagraph`, see the [documentation](https://core.telegram.org/bots/api#richblockparagraph).

    A text paragraph, corresponding to the HTML tag <p>.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """Text of the block."""

    type: Literal["paragraph"] = field(default="paragraph")
    """Type of the block, always `paragraph`."""


class RichBlockSectionHeading(RichBlock, kw_only=True):
    """Object `RichBlockSectionHeading`, see the [documentation](https://core.telegram.org/bots/api#richblocksectionheading).

    A section heading, corresponding to the HTML tags <h1>, <h2>, <h3>, <h4>, <h5>, or <h6>.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """Text of the block."""

    size: int = field()
    """Relative size of the text font; 1-6, 1 is the largest, 6 is the smallest."""

    type: Literal["heading"] = field(default="heading")
    """Type of the block, always `heading`."""


class RichBlockPreformatted(RichBlock, kw_only=True):
    """Object `RichBlockPreformatted`, see the [documentation](https://core.telegram.org/bots/api#richblockpreformatted).

    A preformatted text block, corresponding to the nested HTML tags <pre> and <code>.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """Text of the block."""

    type: Literal["pre"] = field(default="pre")
    """Type of the block, always `pre`."""

    language: Option[str] = field(default=..., converter=From[str | None])
    """Optional. The programming language of the text."""


class RichBlockFooter(RichBlock, kw_only=True):
    """Object `RichBlockFooter`, see the [documentation](https://core.telegram.org/bots/api#richblockfooter).

    A footer, corresponding to the HTML tag <footer>.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """Text of the block."""

    type: Literal["footer"] = field(default="footer")
    """Type of the block, always `footer`."""


class RichBlockDivider(RichBlock, kw_only=True):
    """Object `RichBlockDivider`, see the [documentation](https://core.telegram.org/bots/api#richblockdivider).

    A divider, corresponding to the HTML tag <hr/>.
    """

    type: Literal["divider"] = field(default="divider")
    """Type of the block, always `divider`."""


class RichBlockMathematicalExpression(RichBlock, kw_only=True):
    """Object `RichBlockMathematicalExpression`, see the [documentation](https://core.telegram.org/bots/api#richblockmathematicalexpression).

    A block with a mathematical expression in LaTeX format, corresponding to the custom HTML tag <tg-math-block>.
    """

    expression: str = field()
    """The mathematical expression in LaTeX format."""

    type: Literal["mathematical_expression"] = field(default="mathematical_expression")
    """Type of the block, always `mathematical_expression`."""


class RichBlockAnchor(RichBlock, kw_only=True):
    """Object `RichBlockAnchor`, see the [documentation](https://core.telegram.org/bots/api#richblockanchor).

    A block with an anchor, corresponding to the HTML tag <a> with the attribute name.
    """

    name: str = field()
    """The name of the anchor."""

    type: Literal["anchor"] = field(default="anchor")
    """Type of the block, always `anchor`."""


class RichBlockList(RichBlock, kw_only=True):
    """Object `RichBlockList`, see the [documentation](https://core.telegram.org/bots/api#richblocklist).

    A list of blocks, corresponding to the HTML tag <ul> or <ol> with multiple nested tags <li>.
    """

    items: list[RichBlockListItem] = field()
    """Items of the list."""

    type: Literal["list"] = field(default="list")
    """Type of the block, always `list`."""


class RichBlockBlockQuotation(RichBlock, kw_only=True):
    """Object `RichBlockBlockQuotation`, see the [documentation](https://core.telegram.org/bots/api#richblockblockquotation).

    A block quotation, corresponding to the HTML tag <blockquote>.
    """

    blocks: list[TypeAliases.RichBlock] = field(
        converter=From[
            list[
                "RichBlockParagraph | RichBlockSectionHeading | RichBlockPreformatted | RichBlockFooter | RichBlockDivider | RichBlockMathematicalExpression | RichBlockAnchor | RichBlockList | RichBlockBlockQuotation | RichBlockExpandableBlockQuotation | RichBlockPullQuotation | RichBlockCollage | RichBlockSlideshow | RichBlockTable | RichBlockDetails | RichBlockMap | RichBlockButtons | RichBlockAnimation | RichBlockAudio | RichBlockDocument | RichBlockPhoto | RichBlockVideo | RichBlockVoiceNote | RichBlockThinking"
            ]
        ]
    )
    """Content of the block."""

    type: Literal["blockquote"] = field(default="blockquote")
    """Type of the block, always `blockquote`."""

    credit: Option[TypeAliases.RichText] = field(
        default=...,
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink | None"
        ],
    )
    """Optional. Credit of the block."""


class RichBlockExpandableBlockQuotation(RichBlock, kw_only=True):
    """Object `RichBlockExpandableBlockQuotation`, see the [documentation](https://core.telegram.org/bots/api#richblockexpandableblockquotation).

    A block quotation, corresponding to the HTML tag <blockquote> with custom attribute "expandable".
    """

    blocks: list[
        Sum[
            RichBlockParagraph,
            RichBlockSectionHeading,
            RichBlockPreformatted,
            RichBlockFooter,
            RichBlockDivider,
            RichBlockMathematicalExpression,
            RichBlockAnchor,
            RichBlockList,
            RichBlockBlockQuotation,
            RichBlockExpandableBlockQuotation,
            RichBlockPullQuotation,
            RichBlockCollage,
            RichBlockSlideshow,
            RichBlockTable,
            RichBlockDetails,
            RichBlockMap,
            RichBlockButtons,
            RichBlockAnimation,
            RichBlockAudio,
            RichBlockDocument,
            RichBlockPhoto,
            RichBlockVideo,
            RichBlockVoiceNote,
            RichBlockThinking,
        ]
    ] = field(
        converter=From[
            list[
                "RichBlockParagraph | RichBlockSectionHeading | RichBlockPreformatted | RichBlockFooter | RichBlockDivider | RichBlockMathematicalExpression | RichBlockAnchor | RichBlockList | RichBlockBlockQuotation | RichBlockExpandableBlockQuotation | RichBlockPullQuotation | RichBlockCollage | RichBlockSlideshow | RichBlockTable | RichBlockDetails | RichBlockMap | RichBlockButtons | RichBlockAnimation | RichBlockAudio | RichBlockDocument | RichBlockPhoto | RichBlockVideo | RichBlockVoiceNote | RichBlockThinking"
            ]
        ]
    )
    """Content of the block."""

    type: Literal["expandable_blockquote"] = field(default="expandable_blockquote")
    """Type of the block, always `expandable_blockquote`."""

    credit: Option[TypeAliases.RichText] = field(
        default=...,
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink | None"
        ],
    )
    """Optional. Credit of the block."""


class RichBlockPullQuotation(RichBlock, kw_only=True):
    """Object `RichBlockPullQuotation`, see the [documentation](https://core.telegram.org/bots/api#richblockpullquotation).

    A quotation with centered text, loosely corresponding to the HTML tag <aside>.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """Text of the block."""

    type: Literal["pullquote"] = field(default="pullquote")
    """Type of the block, always `pullquote`."""

    credit: Option[TypeAliases.RichText] = field(
        default=...,
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink | None"
        ],
    )
    """Optional. Credit of the block."""


class RichBlockCollage(RichBlock, kw_only=True):
    """Object `RichBlockCollage`, see the [documentation](https://core.telegram.org/bots/api#richblockcollage).

    A collage, corresponding to the custom HTML tag <tg-collage>.
    """

    blocks: list[TypeAliases.RichBlock] = field(
        converter=From[
            list[
                "RichBlockParagraph | RichBlockSectionHeading | RichBlockPreformatted | RichBlockFooter | RichBlockDivider | RichBlockMathematicalExpression | RichBlockAnchor | RichBlockList | RichBlockBlockQuotation | RichBlockExpandableBlockQuotation | RichBlockPullQuotation | RichBlockCollage | RichBlockSlideshow | RichBlockTable | RichBlockDetails | RichBlockMap | RichBlockButtons | RichBlockAnimation | RichBlockAudio | RichBlockDocument | RichBlockPhoto | RichBlockVideo | RichBlockVoiceNote | RichBlockThinking"
            ]
        ]
    )
    """Elements of the collage."""

    type: Literal["collage"] = field(default="collage")
    """Type of the block, always `collage`."""

    caption: Option[RichBlockCaption] = field(default=..., converter=From["RichBlockCaption | None"])
    """Optional. Caption of the block."""


class RichBlockSlideshow(RichBlock, kw_only=True):
    """Object `RichBlockSlideshow`, see the [documentation](https://core.telegram.org/bots/api#richblockslideshow).

    A slideshow, corresponding to the custom HTML tag <tg-slideshow>.
    """

    blocks: list[TypeAliases.RichBlock] = field(
        converter=From[
            list[
                "RichBlockParagraph | RichBlockSectionHeading | RichBlockPreformatted | RichBlockFooter | RichBlockDivider | RichBlockMathematicalExpression | RichBlockAnchor | RichBlockList | RichBlockBlockQuotation | RichBlockExpandableBlockQuotation | RichBlockPullQuotation | RichBlockCollage | RichBlockSlideshow | RichBlockTable | RichBlockDetails | RichBlockMap | RichBlockButtons | RichBlockAnimation | RichBlockAudio | RichBlockDocument | RichBlockPhoto | RichBlockVideo | RichBlockVoiceNote | RichBlockThinking"
            ]
        ]
    )
    """Elements of the slideshow."""

    type: Literal["slideshow"] = field(default="slideshow")
    """Type of the block, always `slideshow`."""

    caption: Option[RichBlockCaption] = field(default=..., converter=From["RichBlockCaption | None"])
    """Optional. Caption of the block."""


class RichBlockTable(RichBlock, kw_only=True):
    """Object `RichBlockTable`, see the [documentation](https://core.telegram.org/bots/api#richblocktable).

    A table, corresponding to the HTML tag <table>.
    """

    cells: list[list[RichBlockTableCell]] = field()
    """Cells of the table."""

    type: Literal["table"] = field(default="table")
    """Type of the block, always `table`."""

    is_bordered: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the table has borders."""

    is_striped: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the table is striped."""

    is_compact: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if table cells have smaller indents."""

    caption: Option[TypeAliases.RichText] = field(
        default=...,
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink | None"
        ],
    )
    """Optional. Caption of the table."""


class RichBlockDetails(RichBlock, kw_only=True):
    """Object `RichBlockDetails`, see the [documentation](https://core.telegram.org/bots/api#richblockdetails).

    An expandable block for details disclosure, corresponding to the HTML tag <details>.
    """

    summary: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """Always shown summary of the block."""

    blocks: list[TypeAliases.RichBlock] = field(
        converter=From[
            list[
                "RichBlockParagraph | RichBlockSectionHeading | RichBlockPreformatted | RichBlockFooter | RichBlockDivider | RichBlockMathematicalExpression | RichBlockAnchor | RichBlockList | RichBlockBlockQuotation | RichBlockExpandableBlockQuotation | RichBlockPullQuotation | RichBlockCollage | RichBlockSlideshow | RichBlockTable | RichBlockDetails | RichBlockMap | RichBlockButtons | RichBlockAnimation | RichBlockAudio | RichBlockDocument | RichBlockPhoto | RichBlockVideo | RichBlockVoiceNote | RichBlockThinking"
            ]
        ]
    )
    """Content of the block."""

    type: Literal["details"] = field(default="details")
    """Type of the block, always `details`."""

    is_open: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the content of the block is visible by default."""


class RichBlockMap(RichBlock, kw_only=True):
    """Object `RichBlockMap`, see the [documentation](https://core.telegram.org/bots/api#richblockmap).

    A block with a map, corresponding to the custom HTML tag <tg-map>.
    """

    location: Location = field()
    """Location of the center of the map."""

    zoom: int = field()
    """Map zoom level."""

    width: int = field()
    """Expected width of the map."""

    height: int = field()
    """Expected height of the map."""

    type: Literal["map"] = field(default="map")
    """Type of the block, always `map`."""

    caption: Option[RichBlockCaption] = field(default=..., converter=From["RichBlockCaption | None"])
    """Optional. Caption of the block."""


class RichBlockButtons(RichBlock, kw_only=True):
    """Object `RichBlockButtons`, see the [documentation](https://core.telegram.org/bots/api#richblockbuttons).

    A block containing a list of buttons that are shown in one row, corresponding to the custom HTML tag <tg-button-row>.
    """

    buttons: list[RichMessageButton] = field()
    """The buttons."""

    type: Literal["buttons"] = field(default="buttons")
    """Type of the block, always `buttons`."""

    align: Option[HorizontalAlignment] = field(default=..., converter=From[HorizontalAlignment | None])
    """Optional. Horizontal alignment of the buttons. Currently, must be one
    of `left`, `center`, or `right`."""


class RichBlockAnimation(RichBlock, kw_only=True):
    """Object `RichBlockAnimation`, see the [documentation](https://core.telegram.org/bots/api#richblockanimation).

    A block with an animation, corresponding to the HTML tag <video>.
    """

    animation: Animation = field()
    """The animation."""

    type: Literal["animation"] = field(default="animation")
    """Type of the block, always `animation`."""

    has_spoiler: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the media preview is covered by a spoiler animation."""

    caption: Option[RichBlockCaption] = field(default=..., converter=From["RichBlockCaption | None"])
    """Optional. Caption of the block."""


class RichBlockAudio(RichBlock, kw_only=True):
    """Object `RichBlockAudio`, see the [documentation](https://core.telegram.org/bots/api#richblockaudio).

    A block with a music file, corresponding to the HTML tag <audio>.
    """

    audio: Audio = field()
    """The audio."""

    type: Literal["audio"] = field(default="audio")
    """Type of the block, always `audio`."""

    caption: Option[RichBlockCaption] = field(default=..., converter=From["RichBlockCaption | None"])
    """Optional. Caption of the block."""


class RichBlockDocument(RichBlock, kw_only=True):
    """Object `RichBlockDocument`, see the [documentation](https://core.telegram.org/bots/api#richblockdocument).

    A block with a general file, corresponding to the custom HTML tag <tg-document>.
    """

    document: Document = field()
    """The document."""

    type: Literal["document"] = field(default="document")
    """Type of the block, always `document`."""

    caption: Option[RichBlockCaption] = field(default=..., converter=From["RichBlockCaption | None"])
    """Optional. Caption of the block."""


class RichBlockPhoto(RichBlock, kw_only=True):
    """Object `RichBlockPhoto`, see the [documentation](https://core.telegram.org/bots/api#richblockphoto).

    A block with a photo, corresponding to the HTML tag <img>.
    """

    photo: list[PhotoSize] = field()
    """Available sizes of the photo."""

    type: Literal["photo"] = field(default="photo")
    """Type of the block, always `photo`."""

    has_spoiler: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the media preview is covered by a spoiler animation."""

    caption: Option[RichBlockCaption] = field(default=..., converter=From["RichBlockCaption | None"])
    """Optional. Caption of the block."""


class RichBlockVideo(RichBlock, kw_only=True):
    """Object `RichBlockVideo`, see the [documentation](https://core.telegram.org/bots/api#richblockvideo).

    A block with a video, corresponding to the HTML tag <video>.
    """

    video: Video = field()
    """The video."""

    type: Literal["video"] = field(default="video")
    """Type of the block, always `video`."""

    has_spoiler: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the media preview is covered by a spoiler animation."""

    caption: Option[RichBlockCaption] = field(default=..., converter=From["RichBlockCaption | None"])
    """Optional. Caption of the block."""


class RichBlockVoiceNote(RichBlock, kw_only=True):
    """Object `RichBlockVoiceNote`, see the [documentation](https://core.telegram.org/bots/api#richblockvoicenote).

    A block with a voice note, corresponding to the HTML tag <audio>.
    """

    voice_note: Voice = field()
    """The voice note."""

    type: Literal["voice_note"] = field(default="voice_note")
    """Type of the block, always `voice_note`."""

    caption: Option[RichBlockCaption] = field(default=..., converter=From["RichBlockCaption | None"])
    """Optional. Caption of the block."""


class RichBlockThinking(RichBlock, kw_only=True):
    """Object `RichBlockThinking`, see the [documentation](https://core.telegram.org/bots/api#richblockthinking).

    A block with a "Thinking..." placeholder, corresponding to the custom HTML tag <tg-thinking>. The block may be used only in sendRichMessageDraft, therefore it can't be received in messages. See https://t.me/addemoji/AIActions for examples of custom emoji that are recommended for usage in the block.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """Text of the block. See https://t.me/addemoji/AIActions for examples
    of custom emoji that are recommended for usage in the block."""

    type: Literal["thinking"] = field(default="thinking")
    """Type of the block, always `thinking`."""


class InputRichBlockListItem(Model, kw_only=True):
    """Object `InputRichBlockListItem`, see the [documentation](https://core.telegram.org/bots/api#inputrichblocklistitem).

    An item of a list to be sent.
    """

    blocks: list[TypeAliases.InputRichBlock] = field(
        converter=From[
            list[
                "InputRichBlockParagraph | InputRichBlockSectionHeading | InputRichBlockPreformatted | InputRichBlockFooter | InputRichBlockDivider | InputRichBlockMathematicalExpression | InputRichBlockAnchor | InputRichBlockList | InputRichBlockBlockQuotation | InputRichBlockExpandableBlockQuotation | InputRichBlockPullQuotation | InputRichBlockCollage | InputRichBlockSlideshow | InputRichBlockTable | InputRichBlockDetails | InputRichBlockMap | InputRichBlockButtons | InputRichBlockAnimation | InputRichBlockAudio | InputRichBlockDocument | InputRichBlockPhoto | InputRichBlockVideo | InputRichBlockVoiceNote | InputRichBlockThinking"
            ]
        ]
    )
    """The content of the item."""

    has_checkbox: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the item has a checkbox."""

    is_checked: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the item has a checked checkbox."""

    value: Option[int] = field(default=..., converter=From[int | None])
    """Optional. For ordered lists, the numeric value of the item label."""

    type: Option[ListItemLabelType] = field(default=..., converter=From[ListItemLabelType | None])
    """Optional. For ordered lists, the type of the item label; must be one of `a`
    for lowercase letters, `A` for uppercase letters, `i` for lowercase Roman
    numerals, `I` for uppercase Roman numerals, or `1` for decimal numbers."""


class InputRichBlockParagraph(InputRichBlock, kw_only=True):
    """Object `InputRichBlockParagraph`, see the [documentation](https://core.telegram.org/bots/api#inputrichblockparagraph).

    A text paragraph, corresponding to the HTML tag <p>.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """Text of the block."""

    type: Literal["paragraph"] = field(default="paragraph")
    """Type of the block, always `paragraph`."""


class InputRichBlockSectionHeading(InputRichBlock, kw_only=True):
    """Object `InputRichBlockSectionHeading`, see the [documentation](https://core.telegram.org/bots/api#inputrichblocksectionheading).

    A section heading, corresponding to the HTML tags <h1>, <h2>, <h3>, <h4>, <h5>, or <h6>.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """Text of the block."""

    size: int = field()
    """Relative size of the text font; 1-6, 1 is the largest, 6 is the smallest."""

    type: Literal["heading"] = field(default="heading")
    """Type of the block, always `heading`."""


class InputRichBlockPreformatted(InputRichBlock, kw_only=True):
    """Object `InputRichBlockPreformatted`, see the [documentation](https://core.telegram.org/bots/api#inputrichblockpreformatted).

    A preformatted text block, corresponding to the nested HTML tags <pre> and <code>.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """Text of the block."""

    type: Literal["pre"] = field(default="pre")
    """Type of the block, always `pre`."""

    language: Option[str] = field(default=..., converter=From[str | None])
    """Optional. The programming language of the text."""


class InputRichBlockFooter(InputRichBlock, kw_only=True):
    """Object `InputRichBlockFooter`, see the [documentation](https://core.telegram.org/bots/api#inputrichblockfooter).

    A footer, corresponding to the HTML tag <footer>.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """Text of the block."""

    type: Literal["footer"] = field(default="footer")
    """Type of the block, always `footer`."""


class InputRichBlockDivider(InputRichBlock, kw_only=True):
    """Object `InputRichBlockDivider`, see the [documentation](https://core.telegram.org/bots/api#inputrichblockdivider).

    A divider, corresponding to the HTML tag <hr/>.
    """

    type: Literal["divider"] = field(default="divider")
    """Type of the block, always `divider`."""


class InputRichBlockMathematicalExpression(InputRichBlock, kw_only=True):
    """Object `InputRichBlockMathematicalExpression`, see the [documentation](https://core.telegram.org/bots/api#inputrichblockmathematicalexpression).

    A block with a mathematical expression in LaTeX format, corresponding to the custom HTML tag <tg-math-block>.
    """

    expression: str = field()
    """The mathematical expression in LaTeX format."""

    type: Literal["mathematical_expression"] = field(default="mathematical_expression")
    """Type of the block, always `mathematical_expression`."""


class InputRichBlockAnchor(InputRichBlock, kw_only=True):
    """Object `InputRichBlockAnchor`, see the [documentation](https://core.telegram.org/bots/api#inputrichblockanchor).

    A block with an anchor, corresponding to the HTML tag <a> with the attribute name.
    """

    name: str = field()
    """The name of the anchor."""

    type: Literal["anchor"] = field(default="anchor")
    """Type of the block, always `anchor`."""


class InputRichBlockList(InputRichBlock, kw_only=True):
    """Object `InputRichBlockList`, see the [documentation](https://core.telegram.org/bots/api#inputrichblocklist).

    A list of blocks, corresponding to the HTML tag <ul> or <ol> with multiple nested tags <li>.
    """

    items: list[InputRichBlockListItem] = field()
    """Items of the list."""

    type: Literal["list"] = field(default="list")
    """Type of the block, always `list`."""


class InputRichBlockBlockQuotation(InputRichBlock, kw_only=True):
    """Object `InputRichBlockBlockQuotation`, see the [documentation](https://core.telegram.org/bots/api#inputrichblockblockquotation).

    A block quotation, corresponding to the HTML tag <blockquote>.
    """

    blocks: list[TypeAliases.InputRichBlock] = field(
        converter=From[
            list[
                "InputRichBlockParagraph | InputRichBlockSectionHeading | InputRichBlockPreformatted | InputRichBlockFooter | InputRichBlockDivider | InputRichBlockMathematicalExpression | InputRichBlockAnchor | InputRichBlockList | InputRichBlockBlockQuotation | InputRichBlockExpandableBlockQuotation | InputRichBlockPullQuotation | InputRichBlockCollage | InputRichBlockSlideshow | InputRichBlockTable | InputRichBlockDetails | InputRichBlockMap | InputRichBlockButtons | InputRichBlockAnimation | InputRichBlockAudio | InputRichBlockDocument | InputRichBlockPhoto | InputRichBlockVideo | InputRichBlockVoiceNote | InputRichBlockThinking"
            ]
        ]
    )
    """Content of the block."""

    type: Literal["blockquote"] = field(default="blockquote")
    """Type of the block, always `blockquote`."""

    credit: Option[TypeAliases.RichText] = field(
        default=...,
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink | None"
        ],
    )
    """Optional. Credit of the block."""


class InputRichBlockExpandableBlockQuotation(InputRichBlock, kw_only=True):
    """Object `InputRichBlockExpandableBlockQuotation`, see the [documentation](https://core.telegram.org/bots/api#inputrichblockexpandableblockquotation).

    A block quotation, corresponding to the HTML tag <blockquote> with custom attribute "expandable".
    """

    blocks: list[
        Sum[
            InputRichBlockParagraph,
            InputRichBlockSectionHeading,
            InputRichBlockPreformatted,
            InputRichBlockFooter,
            InputRichBlockDivider,
            InputRichBlockMathematicalExpression,
            InputRichBlockAnchor,
            InputRichBlockList,
            InputRichBlockBlockQuotation,
            InputRichBlockExpandableBlockQuotation,
            InputRichBlockPullQuotation,
            InputRichBlockCollage,
            InputRichBlockSlideshow,
            InputRichBlockTable,
            InputRichBlockDetails,
            InputRichBlockMap,
            InputRichBlockButtons,
            InputRichBlockAnimation,
            InputRichBlockAudio,
            InputRichBlockDocument,
            InputRichBlockPhoto,
            InputRichBlockVideo,
            InputRichBlockVoiceNote,
            InputRichBlockThinking,
        ]
    ] = field(
        converter=From[
            list[
                "InputRichBlockParagraph | InputRichBlockSectionHeading | InputRichBlockPreformatted | InputRichBlockFooter | InputRichBlockDivider | InputRichBlockMathematicalExpression | InputRichBlockAnchor | InputRichBlockList | InputRichBlockBlockQuotation | InputRichBlockExpandableBlockQuotation | InputRichBlockPullQuotation | InputRichBlockCollage | InputRichBlockSlideshow | InputRichBlockTable | InputRichBlockDetails | InputRichBlockMap | InputRichBlockButtons | InputRichBlockAnimation | InputRichBlockAudio | InputRichBlockDocument | InputRichBlockPhoto | InputRichBlockVideo | InputRichBlockVoiceNote | InputRichBlockThinking"
            ]
        ]
    )
    """Content of the block."""

    type: Literal["expandable_blockquote"] = field(default="expandable_blockquote")
    """Type of the block, always `expandable_blockquote`."""

    credit: Option[TypeAliases.RichText] = field(
        default=...,
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink | None"
        ],
    )
    """Optional. Credit of the block."""


class InputRichBlockPullQuotation(InputRichBlock, kw_only=True):
    """Object `InputRichBlockPullQuotation`, see the [documentation](https://core.telegram.org/bots/api#inputrichblockpullquotation).

    A quotation with centered text, loosely corresponding to the HTML tag <aside>.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """Text of the block."""

    type: Literal["pullquote"] = field(default="pullquote")
    """Type of the block, always `pullquote`."""

    credit: Option[TypeAliases.RichText] = field(
        default=...,
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink | None"
        ],
    )
    """Optional. Credit of the block."""


class InputRichBlockCollage(InputRichBlock, kw_only=True):
    """Object `InputRichBlockCollage`, see the [documentation](https://core.telegram.org/bots/api#inputrichblockcollage).

    A collage, corresponding to the custom HTML tag <tg-collage>.
    """

    blocks: list[TypeAliases.InputRichBlock] = field(
        converter=From[
            list[
                "InputRichBlockParagraph | InputRichBlockSectionHeading | InputRichBlockPreformatted | InputRichBlockFooter | InputRichBlockDivider | InputRichBlockMathematicalExpression | InputRichBlockAnchor | InputRichBlockList | InputRichBlockBlockQuotation | InputRichBlockExpandableBlockQuotation | InputRichBlockPullQuotation | InputRichBlockCollage | InputRichBlockSlideshow | InputRichBlockTable | InputRichBlockDetails | InputRichBlockMap | InputRichBlockButtons | InputRichBlockAnimation | InputRichBlockAudio | InputRichBlockDocument | InputRichBlockPhoto | InputRichBlockVideo | InputRichBlockVoiceNote | InputRichBlockThinking"
            ]
        ]
    )
    """Elements of the collage."""

    type: Literal["collage"] = field(default="collage")
    """Type of the block, always `collage`."""

    caption: Option[RichBlockCaption] = field(default=..., converter=From["RichBlockCaption | None"])
    """Optional. Caption of the block."""


class InputRichBlockSlideshow(InputRichBlock, kw_only=True):
    """Object `InputRichBlockSlideshow`, see the [documentation](https://core.telegram.org/bots/api#inputrichblockslideshow).

    A slideshow, corresponding to the custom HTML tag <tg-slideshow>.
    """

    blocks: list[TypeAliases.InputRichBlock] = field(
        converter=From[
            list[
                "InputRichBlockParagraph | InputRichBlockSectionHeading | InputRichBlockPreformatted | InputRichBlockFooter | InputRichBlockDivider | InputRichBlockMathematicalExpression | InputRichBlockAnchor | InputRichBlockList | InputRichBlockBlockQuotation | InputRichBlockExpandableBlockQuotation | InputRichBlockPullQuotation | InputRichBlockCollage | InputRichBlockSlideshow | InputRichBlockTable | InputRichBlockDetails | InputRichBlockMap | InputRichBlockButtons | InputRichBlockAnimation | InputRichBlockAudio | InputRichBlockDocument | InputRichBlockPhoto | InputRichBlockVideo | InputRichBlockVoiceNote | InputRichBlockThinking"
            ]
        ]
    )
    """Elements of the slideshow."""

    type: Literal["slideshow"] = field(default="slideshow")
    """Type of the block, always `slideshow`."""

    caption: Option[RichBlockCaption] = field(default=..., converter=From["RichBlockCaption | None"])
    """Optional. Caption of the block."""


class InputRichBlockTable(InputRichBlock, kw_only=True):
    """Object `InputRichBlockTable`, see the [documentation](https://core.telegram.org/bots/api#inputrichblocktable).

    A table, corresponding to the HTML tag <table>.
    """

    cells: list[list[RichBlockTableCell]] = field()
    """Cells of the table."""

    type: Literal["table"] = field(default="table")
    """Type of the block, always `table`."""

    is_bordered: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the table has borders."""

    is_striped: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the table is striped."""

    is_compact: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if table cells must have smaller indents."""

    caption: Option[TypeAliases.RichText] = field(
        default=...,
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink | None"
        ],
    )
    """Optional. Caption of the table."""


class InputRichBlockDetails(InputRichBlock, kw_only=True):
    """Object `InputRichBlockDetails`, see the [documentation](https://core.telegram.org/bots/api#inputrichblockdetails).

    An expandable block for details disclosure, corresponding to the HTML tag <details>.
    """

    summary: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """Always shown summary of the block."""

    blocks: list[TypeAliases.InputRichBlock] = field(
        converter=From[
            list[
                "InputRichBlockParagraph | InputRichBlockSectionHeading | InputRichBlockPreformatted | InputRichBlockFooter | InputRichBlockDivider | InputRichBlockMathematicalExpression | InputRichBlockAnchor | InputRichBlockList | InputRichBlockBlockQuotation | InputRichBlockExpandableBlockQuotation | InputRichBlockPullQuotation | InputRichBlockCollage | InputRichBlockSlideshow | InputRichBlockTable | InputRichBlockDetails | InputRichBlockMap | InputRichBlockButtons | InputRichBlockAnimation | InputRichBlockAudio | InputRichBlockDocument | InputRichBlockPhoto | InputRichBlockVideo | InputRichBlockVoiceNote | InputRichBlockThinking"
            ]
        ]
    )
    """Content of the block."""

    type: Literal["details"] = field(default="details")
    """Type of the block, always `details`."""

    is_open: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the content of the block is visible by default."""


class InputRichBlockMap(InputRichBlock, kw_only=True):
    """Object `InputRichBlockMap`, see the [documentation](https://core.telegram.org/bots/api#inputrichblockmap).

    A block with a map, corresponding to the custom HTML tag <tg-map>. The map's width and height must not exceed 10000 in total. The width and height ratio must be at most 20.
    """

    location: Location = field()
    """Location of the center of the map."""

    type: Literal["map"] = field(default="map")
    """Type of the block, always `map`."""

    zoom: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Map zoom level; 0-24."""

    width: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Map width; 0-10000."""

    height: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Map height; 0-10000."""

    caption: Option[RichBlockCaption] = field(default=..., converter=From["RichBlockCaption | None"])
    """Optional. Caption of the block."""


class InputRichBlockButtons(InputRichBlock, kw_only=True):
    """Object `InputRichBlockButtons`, see the [documentation](https://core.telegram.org/bots/api#inputrichblockbuttons).

    A block containing a list of buttons that are shown in one row, corresponding to the custom HTML tag <tg-button-row>.
    """

    buttons: list[RichMessageButton] = field()
    """List of 1-8 buttons to send."""

    type: Literal["buttons"] = field(default="buttons")
    """Type of the block, always `buttons`."""

    align: Option[HorizontalAlignment] = field(default=..., converter=From[HorizontalAlignment | None])
    """Optional. Horizontal alignment of the buttons. Currently, must be one
    of `left`, `center`, or `right`."""


class InputRichBlockAnimation(InputRichBlock, kw_only=True):
    """Object `InputRichBlockAnimation`, see the [documentation](https://core.telegram.org/bots/api#inputrichblockanimation).

    A block with an animation, corresponding to the HTML tag <video>.
    """

    animation: InputMediaAnimation = field()
    """The animation. Caption is ignored."""

    type: Literal["animation"] = field(default="animation")
    """Type of the block, always `animation`."""

    caption: Option[RichBlockCaption] = field(default=..., converter=From["RichBlockCaption | None"])
    """Optional. Caption of the block."""


class InputRichBlockAudio(InputRichBlock, kw_only=True):
    """Object `InputRichBlockAudio`, see the [documentation](https://core.telegram.org/bots/api#inputrichblockaudio).

    A block with a music file, corresponding to the HTML tag <audio>.
    """

    audio: InputMediaAudio = field()
    """The audio. Caption is ignored."""

    type: Literal["audio"] = field(default="audio")
    """Type of the block, always `audio`."""

    caption: Option[RichBlockCaption] = field(default=..., converter=From["RichBlockCaption | None"])
    """Optional. Caption of the block."""


class InputRichBlockDocument(InputRichBlock, kw_only=True):
    """Object `InputRichBlockDocument`, see the [documentation](https://core.telegram.org/bots/api#inputrichblockdocument).

    A block with a general file, corresponding to the custom HTML tag <tg-document>.
    """

    document: InputMediaDocument = field()
    """The document. Caption is ignored."""

    type: Literal["document"] = field(default="document")
    """Type of the block, always `document`."""

    caption: Option[RichBlockCaption] = field(default=..., converter=From["RichBlockCaption | None"])
    """Optional. Caption of the block."""


class InputRichBlockPhoto(InputRichBlock, kw_only=True):
    """Object `InputRichBlockPhoto`, see the [documentation](https://core.telegram.org/bots/api#inputrichblockphoto).

    A block with a photo, corresponding to the HTML tag <img>.
    """

    photo: InputMediaPhoto = field()
    """The photo. Caption is ignored."""

    type: Literal["photo"] = field(default="photo")
    """Type of the block, always `photo`."""

    caption: Option[RichBlockCaption] = field(default=..., converter=From["RichBlockCaption | None"])
    """Optional. Caption of the block."""


class InputRichBlockVideo(InputRichBlock, kw_only=True):
    """Object `InputRichBlockVideo`, see the [documentation](https://core.telegram.org/bots/api#inputrichblockvideo).

    A block with a video, corresponding to the HTML tag <video>.
    """

    video: InputMediaVideo = field()
    """The video. Caption is ignored."""

    type: Literal["video"] = field(default="video")
    """Type of the block, always `video`."""

    caption: Option[RichBlockCaption] = field(default=..., converter=From["RichBlockCaption | None"])
    """Optional. Caption of the block."""


class InputRichBlockVoiceNote(InputRichBlock, kw_only=True):
    """Object `InputRichBlockVoiceNote`, see the [documentation](https://core.telegram.org/bots/api#inputrichblockvoicenote).

    A block with a voice note, corresponding to the HTML tag <audio>.
    """

    voice_note: InputMediaVoiceNote = field()
    """The voice note. Caption is ignored."""

    type: Literal["voice_note"] = field(default="voice_note")
    """Type of the block, always `voice_note`."""

    caption: Option[RichBlockCaption] = field(default=..., converter=From["RichBlockCaption | None"])
    """Optional. Caption of the block."""


class InputRichBlockThinking(InputRichBlock, kw_only=True):
    """Object `InputRichBlockThinking`, see the [documentation](https://core.telegram.org/bots/api#inputrichblockthinking).

    A block with a "Thinking..." placeholder, corresponding to the custom HTML tag <tg-thinking>. The block may be used only in sendRichMessageDraft, therefore it can't be received in messages. See https://t.me/addemoji/AIActions for examples of custom emoji that are recommended for usage in the block.
    """

    text: TypeAliases.RichText = field(
        converter=From[
            "str | list[RichText] | RichTextBold | RichTextItalic | RichTextUnderline | RichTextStrikethrough | RichTextSpoiler | RichTextDateTime | RichTextTextMention | RichTextSubscript | RichTextSuperscript | RichTextMarked | RichTextCode | RichTextCustomEmoji | RichTextMathematicalExpression | RichTextUrl | RichTextEmailAddress | RichTextPhoneNumber | RichTextBankCardNumber | RichTextTonAddress | RichTextMention | RichTextHashtag | RichTextCashtag | RichTextBotCommand | RichTextButton | RichTextAnchor | RichTextAnchorLink | RichTextReference | RichTextReferenceLink"
        ]
    )
    """Text of the block. See https://t.me/addemoji/AIActions for examples
    of custom emoji that are recommended for usage in the block."""

    type: Literal["thinking"] = field(default="thinking")
    """Type of the block, always `thinking`."""


class InlineQuery(Model, kw_only=True):
    """Object `InlineQuery`, see the [documentation](https://core.telegram.org/bots/api#inlinequery).

    This object represents an incoming inline query. When the user sends an empty query, your bot could return some default or trending results.
    """

    id: str = field()
    """Unique identifier for this query."""

    from_: User = field()
    """Sender."""

    query: str = field()
    """Text of the query (up to 256 characters)."""

    offset: str = field()
    """Offset of the results to be returned, can be controlled by the bot."""

    chat_type: Option[ChatType] = field(default=..., converter=From[ChatType | None])
    """Optional. Type of the chat from which the inline query was sent. Can be either
    `sender` for a private chat with the inline query sender, `private`, `group`,
    `supergroup`, or `channel`. The chat type should be always known for requests
    sent from official clients and most third-party clients, unless the request
    was sent from a secret chat."""

    location: Option[Location] = field(default=..., converter=From["Location | None"])
    """Optional. Sender location, only for bots that enabled user location requests
    via @BotFather or using the parameter needs_inline_query_location of
    the method setMySettings."""


class InlineQueryResultsButton(Model, kw_only=True):
    """Object `InlineQueryResultsButton`, see the [documentation](https://core.telegram.org/bots/api#inlinequeryresultsbutton).

    This object represents a button to be shown above inline query results. You must use exactly one of the optional fields.
    """

    text: str = field()
    """Label text on the button."""

    web_app: Option[WebAppInfo] = field(default=..., converter=From["WebAppInfo | None"])
    """Optional. Description of the Web App that will be launched when the user
    presses the button. The Web App will be able to switch back to the inline mode
    using the method switchInlineQuery inside the Web App."""

    start_parameter: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Deep-linking parameter for the /start message sent to the bot
    when a user presses the button. 1-64 characters, only A-Z, a-z, 0-9, _ and
    - are allowed. Example: An inline bot that sends YouTube videos can ask the
    user to connect the bot to their YouTube account to adapt search results
    accordingly. To do this, it displays a 'Connect your YouTube account' button
    above the results, or even before showing any. The user presses the button,
    switches to a private chat with the bot and, in doing so, passes a start parameter
    that instructs the bot to return an OAuth link. Once done, the bot can offer
    a switch_inline button so that the user can easily return to the chat where
    they wanted to use the bot's inline capabilities."""


class InlineQueryResultArticle(InlineQueryResult, kw_only=True):
    """Object `InlineQueryResultArticle`, see the [documentation](https://core.telegram.org/bots/api#inlinequeryresultarticle).

    Represents a link to an article or web page.
    """

    title: str = field()
    """Title of the result."""

    input_message_content: TypeAliases.InlineInputMessageContent = field(
        converter=From[
            "InputTextMessageContent | InputRichMessageContent | InputLocationMessageContent | InputVenueMessageContent | InputContactMessageContent | InputInvoiceMessageContent | InputWidgetMessageContent | InputSharedWidgetMessageContent"
        ]
    )
    """Content of the message to be sent."""

    type: Literal["article"] = field(default="article")
    """Type of the result, must be article."""

    id: str = field(default_factory=lambda: secrets.token_urlsafe(32))
    """Unique identifier for this result, 1-64 Bytes."""

    reply_markup: Option[InlineKeyboardMarkup] = field(default=..., converter=From["InlineKeyboardMarkup | None"])
    """Optional. Inline keyboard attached to the message."""

    url: Option[str] = field(default=..., converter=From[str | None])
    """Optional. URL of the result."""

    description: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Short description of the result."""

    thumbnail_url: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Url of the thumbnail for the result."""

    thumbnail_width: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Thumbnail width."""

    thumbnail_height: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Thumbnail height."""


class InlineQueryResultPhoto(InlineQueryResult, kw_only=True):
    """Object `InlineQueryResultPhoto`, see the [documentation](https://core.telegram.org/bots/api#inlinequeryresultphoto).

    Represents a link to a photo. By default, this photo will be sent by the user with optional caption. Alternatively, you can use input_message_content to send a message with the specified content instead of the photo.
    """

    photo_url: str = field()
    """A valid URL of the photo. Photo must be in JPEG format. Photo size must not
    exceed 5MB."""

    thumbnail_url: str = field()
    """URL of the thumbnail for the photo."""

    type: Literal["photo"] = field(default="photo")
    """Type of the result, must be photo."""

    id: str = field(default_factory=lambda: secrets.token_urlsafe(32))
    """Unique identifier for this result, 1-64 bytes."""

    photo_width: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Width of the photo."""

    photo_height: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Height of the photo."""

    title: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Title for the result."""

    description: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Short description of the result."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Caption of the photo to be sent, 0-1024 characters after entities
    parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the photo caption. See formatting
    options for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    show_caption_above_media: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the caption must be shown above the message media."""

    reply_markup: Option[InlineKeyboardMarkup] = field(default=..., converter=From["InlineKeyboardMarkup | None"])
    """Optional. Inline keyboard attached to the message."""

    input_message_content: Option[TypeAliases.InlineInputMessageContent] = field(
        default=...,
        converter=From[
            "InputTextMessageContent | InputRichMessageContent | InputLocationMessageContent | InputVenueMessageContent | InputContactMessageContent | InputInvoiceMessageContent | InputWidgetMessageContent | InputSharedWidgetMessageContent | None"
        ],
    )
    """Optional. Content of the message to be sent instead of the photo."""


class InlineQueryResultGif(InlineQueryResult, kw_only=True):
    """Object `InlineQueryResultGif`, see the [documentation](https://core.telegram.org/bots/api#inlinequeryresultgif).

    Represents a link to an animated GIF file. By default, this animated GIF file will be sent by the user with optional caption. Alternatively, you can use input_message_content to send a message with the specified content instead of the animation.
    """

    gif_url: str = field()
    """A valid URL for the GIF file."""

    thumbnail_url: str = field()
    """URL of the static (JPEG or GIF) or animated (MPEG4) thumbnail for the result."""

    type: Literal["gif"] = field(default="gif")
    """Type of the result, must be gif."""

    id: str = field(default_factory=lambda: secrets.token_urlsafe(32))
    """Unique identifier for this result, 1-64 bytes."""

    gif_width: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Width of the GIF."""

    gif_height: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Height of the GIF."""

    gif_duration: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Duration of the GIF in seconds."""

    thumbnail_mime_type: Option[InlineQueryResultMpeg4GifThumbnailMimeType] = field(
        default=..., converter=From[InlineQueryResultMpeg4GifThumbnailMimeType | None]
    )
    """Optional. MIME type of the thumbnail, must be one of `image/jpeg`, `image/gif`,
    or `video/mp4`. Defaults to `image/jpeg`."""

    title: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Title for the result."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Caption of the GIF file to be sent, 0-1024 characters after entities
    parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the caption. See formatting options
    for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    show_caption_above_media: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the caption must be shown above the message media."""

    reply_markup: Option[InlineKeyboardMarkup] = field(default=..., converter=From["InlineKeyboardMarkup | None"])
    """Optional. Inline keyboard attached to the message."""

    input_message_content: Option[TypeAliases.InlineInputMessageContent] = field(
        default=...,
        converter=From[
            "InputTextMessageContent | InputRichMessageContent | InputLocationMessageContent | InputVenueMessageContent | InputContactMessageContent | InputInvoiceMessageContent | InputWidgetMessageContent | InputSharedWidgetMessageContent | None"
        ],
    )
    """Optional. Content of the message to be sent instead of the GIF animation."""


class InlineQueryResultMpeg4Gif(InlineQueryResult, kw_only=True):
    """Object `InlineQueryResultMpeg4Gif`, see the [documentation](https://core.telegram.org/bots/api#inlinequeryresultmpeg4gif).

    Represents a link to a video animation (H.264/MPEG-4 AVC video without sound). By default, this animated MPEG-4 file will be sent by the user with optional caption. Alternatively, you can use input_message_content to send a message with the specified content instead of the animation.
    """

    mpeg4_url: str = field()
    """A valid URL for the MPEG4 file."""

    thumbnail_url: str = field()
    """URL of the static (JPEG or GIF) or animated (MPEG4) thumbnail for the result."""

    type: Literal["mpeg4_gif"] = field(default="mpeg4_gif")
    """Type of the result, must be mpeg4_gif."""

    id: str = field(default_factory=lambda: secrets.token_urlsafe(32))
    """Unique identifier for this result, 1-64 bytes."""

    mpeg4_width: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Video width."""

    mpeg4_height: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Video height."""

    mpeg4_duration: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Video duration in seconds."""

    thumbnail_mime_type: Option[InlineQueryResultMpeg4GifThumbnailMimeType] = field(
        default=..., converter=From[InlineQueryResultMpeg4GifThumbnailMimeType | None]
    )
    """Optional. MIME type of the thumbnail, must be one of `image/jpeg`, `image/gif`,
    or `video/mp4`. Defaults to `image/jpeg`."""

    title: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Title for the result."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Caption of the MPEG-4 file to be sent, 0-1024 characters after
    entities parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the caption. See formatting options
    for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    show_caption_above_media: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the caption must be shown above the message media."""

    reply_markup: Option[InlineKeyboardMarkup] = field(default=..., converter=From["InlineKeyboardMarkup | None"])
    """Optional. Inline keyboard attached to the message."""

    input_message_content: Option[TypeAliases.InlineInputMessageContent] = field(
        default=...,
        converter=From[
            "InputTextMessageContent | InputRichMessageContent | InputLocationMessageContent | InputVenueMessageContent | InputContactMessageContent | InputInvoiceMessageContent | InputWidgetMessageContent | InputSharedWidgetMessageContent | None"
        ],
    )
    """Optional. Content of the message to be sent instead of the video animation."""


class InlineQueryResultVideo(InlineQueryResult, kw_only=True):
    """Object `InlineQueryResultVideo`, see the [documentation](https://core.telegram.org/bots/api#inlinequeryresultvideo).

    Represents a link to a page containing an embedded video player or a video file. By default, this video file will be sent by the user with an optional caption. Alternatively, you can use input_message_content to send a message with the specified content instead of the video.
    """

    video_url: str = field()
    """A valid URL for the embedded video player or video file."""

    thumbnail_url: str = field()
    """URL of the thumbnail (JPEG only) for the video."""

    title: str = field()
    """Title for the result."""

    type: Literal["video"] = field(default="video")
    """Type of the result, must be video."""

    id: str = field(default_factory=lambda: secrets.token_urlsafe(32))
    """Unique identifier for this result, 1-64 bytes."""

    mime_type: InlineQueryResultVideoMimeType = field(default=InlineQueryResultVideoMimeType.TEXT_HTML)
    """MIME type of the content of the video URL, `text/html` or `video/mp4`."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Caption of the video to be sent, 0-1024 characters after entities
    parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the video caption. See formatting
    options for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    show_caption_above_media: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the caption must be shown above the message media."""

    video_width: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Video width."""

    video_height: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Video height."""

    video_duration: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Video duration in seconds."""

    description: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Short description of the result."""

    reply_markup: Option[InlineKeyboardMarkup] = field(default=..., converter=From["InlineKeyboardMarkup | None"])
    """Optional. Inline keyboard attached to the message."""

    input_message_content: Option[TypeAliases.InlineInputMessageContent] = field(
        default=...,
        converter=From[
            "InputTextMessageContent | InputRichMessageContent | InputLocationMessageContent | InputVenueMessageContent | InputContactMessageContent | InputInvoiceMessageContent | InputWidgetMessageContent | InputSharedWidgetMessageContent | None"
        ],
    )
    """Optional. Content of the message to be sent instead of the video. This field
    is required if InlineQueryResultVideo is used to send an HTML-page as a
    result (e.g., a YouTube video)."""


class InlineQueryResultAudio(InlineQueryResult, kw_only=True):
    """Object `InlineQueryResultAudio`, see the [documentation](https://core.telegram.org/bots/api#inlinequeryresultaudio).

    Represents a link to an MP3 audio file. By default, this audio file will be sent by the user. Alternatively, you can use input_message_content to send a message with the specified content instead of the audio.
    """

    audio_url: str = field()
    """A valid URL for the audio file."""

    title: str = field()
    """Title."""

    type: Literal["audio"] = field(default="audio")
    """Type of the result, must be audio."""

    id: str = field(default_factory=lambda: secrets.token_urlsafe(32))
    """Unique identifier for this result, 1-64 bytes."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Caption, 0-1024 characters after entities parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the audio caption. See formatting
    options for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    performer: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Performer."""

    audio_duration: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Audio duration in seconds."""

    reply_markup: Option[InlineKeyboardMarkup] = field(default=..., converter=From["InlineKeyboardMarkup | None"])
    """Optional. Inline keyboard attached to the message."""

    input_message_content: Option[TypeAliases.InlineInputMessageContent] = field(
        default=...,
        converter=From[
            "InputTextMessageContent | InputRichMessageContent | InputLocationMessageContent | InputVenueMessageContent | InputContactMessageContent | InputInvoiceMessageContent | InputWidgetMessageContent | InputSharedWidgetMessageContent | None"
        ],
    )
    """Optional. Content of the message to be sent instead of the audio."""


class InlineQueryResultVoice(InlineQueryResult, kw_only=True):
    """Object `InlineQueryResultVoice`, see the [documentation](https://core.telegram.org/bots/api#inlinequeryresultvoice).

    Represents a link to a voice recording in an .OGG container encoded with OPUS. By default, this voice recording will be sent by the user. Alternatively, you can use input_message_content to send a message with the specified content instead of the the voice message.
    """

    voice_url: str = field()
    """A valid URL for the voice recording."""

    title: str = field()
    """Recording title."""

    type: Literal["voice"] = field(default="voice")
    """Type of the result, must be voice."""

    id: str = field(default_factory=lambda: secrets.token_urlsafe(32))
    """Unique identifier for this result, 1-64 bytes."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Caption, 0-1024 characters after entities parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the voice message caption. See formatting
    options for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    voice_duration: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Recording duration in seconds."""

    reply_markup: Option[InlineKeyboardMarkup] = field(default=..., converter=From["InlineKeyboardMarkup | None"])
    """Optional. Inline keyboard attached to the message."""

    input_message_content: Option[TypeAliases.InlineInputMessageContent] = field(
        default=...,
        converter=From[
            "InputTextMessageContent | InputRichMessageContent | InputLocationMessageContent | InputVenueMessageContent | InputContactMessageContent | InputInvoiceMessageContent | InputWidgetMessageContent | InputSharedWidgetMessageContent | None"
        ],
    )
    """Optional. Content of the message to be sent instead of the voice recording."""


class InlineQueryResultDocument(InlineQueryResult, kw_only=True):
    """Object `InlineQueryResultDocument`, see the [documentation](https://core.telegram.org/bots/api#inlinequeryresultdocument).

    Represents a link to a file. By default, this file will be sent by the user with an optional caption. Alternatively, you can use input_message_content to send a message with the specified content instead of the file. Currently, only .PDF and .ZIP files can be sent using this method.
    """

    title: str = field()
    """Title for the result."""

    document_url: str = field()
    """A valid URL for the file."""

    type: Literal["document"] = field(default="document")
    """Type of the result, must be document."""

    id: str = field(default_factory=lambda: secrets.token_urlsafe(32))
    """Unique identifier for this result, 1-64 bytes."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Caption of the document to be sent, 0-1024 characters after entities
    parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the document caption. See formatting
    options for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    mime_type: InlineQueryResultDocumentMimeType = field(default=InlineQueryResultDocumentMimeType.APPLICATION_PDF)
    """MIME type of the content of the file, either `application/pdf` or `application/zip`."""

    description: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Short description of the result."""

    reply_markup: Option[InlineKeyboardMarkup] = field(default=..., converter=From["InlineKeyboardMarkup | None"])
    """Optional. Inline keyboard attached to the message."""

    input_message_content: Option[TypeAliases.InlineInputMessageContent] = field(
        default=...,
        converter=From[
            "InputTextMessageContent | InputRichMessageContent | InputLocationMessageContent | InputVenueMessageContent | InputContactMessageContent | InputInvoiceMessageContent | InputWidgetMessageContent | InputSharedWidgetMessageContent | None"
        ],
    )
    """Optional. Content of the message to be sent instead of the file."""

    thumbnail_url: Option[str] = field(default=..., converter=From[str | None])
    """Optional. URL of the thumbnail (JPEG only) for the file."""

    thumbnail_width: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Thumbnail width."""

    thumbnail_height: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Thumbnail height."""


class InlineQueryResultLocation(InlineQueryResult, kw_only=True):
    """Object `InlineQueryResultLocation`, see the [documentation](https://core.telegram.org/bots/api#inlinequeryresultlocation).

    Represents a location on a map. By default, the location will be sent by the user. Alternatively, you can use input_message_content to send a message with the specified content instead of the location.
    """

    latitude: float = field()
    """Location latitude in degrees."""

    longitude: float = field()
    """Location longitude in degrees."""

    title: str = field()
    """Location title."""

    type: Literal["location"] = field(default="location")
    """Type of the result, must be location."""

    id: str = field(default_factory=lambda: secrets.token_urlsafe(64))
    """Unique identifier for this result, 1-64 Bytes."""

    horizontal_accuracy: Option[float] = field(default=..., converter=From[float | None])
    """Optional. The radius of uncertainty for the location, measured in meters;
    0-1500."""

    live_period: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Period in seconds during which the location can be updated, must
    be between 60 and 86400, or 0x7FFFFFFF for live locations that can be edited
    indefinitely."""

    heading: Option[int] = field(default=..., converter=From[int | None])
    """Optional. For live locations, a direction in which the user is moving, in
    degrees. Must be between 1 and 360 if specified."""

    proximity_alert_radius: Option[int] = field(default=..., converter=From[int | None])
    """Optional. For live locations, a maximum distance for proximity alerts
    about approaching another chat member, in meters. Must be between 1 and
    100000 if specified."""

    reply_markup: Option[InlineKeyboardMarkup] = field(default=..., converter=From["InlineKeyboardMarkup | None"])
    """Optional. Inline keyboard attached to the message."""

    input_message_content: Option[TypeAliases.InlineInputMessageContent] = field(
        default=...,
        converter=From[
            "InputTextMessageContent | InputRichMessageContent | InputLocationMessageContent | InputVenueMessageContent | InputContactMessageContent | InputInvoiceMessageContent | InputWidgetMessageContent | InputSharedWidgetMessageContent | None"
        ],
    )
    """Optional. Content of the message to be sent instead of the location."""

    thumbnail_url: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Url of the thumbnail for the result."""

    thumbnail_width: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Thumbnail width."""

    thumbnail_height: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Thumbnail height."""


class InlineQueryResultVenue(InlineQueryResult, kw_only=True):
    """Object `InlineQueryResultVenue`, see the [documentation](https://core.telegram.org/bots/api#inlinequeryresultvenue).

    Represents a venue. By default, the venue will be sent by the user. Alternatively, you can use input_message_content to send a message with the specified content instead of the venue.
    """

    latitude: float = field()
    """Latitude of the venue location in degrees."""

    longitude: float = field()
    """Longitude of the venue location in degrees."""

    title: str = field()
    """Title of the venue."""

    address: str = field()
    """Address of the venue."""

    type: Literal["venue"] = field(default="venue")
    """Type of the result, must be venue."""

    id: str = field(default_factory=lambda: secrets.token_urlsafe(32))
    """Unique identifier for this result, 1-64 Bytes."""

    foursquare_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Foursquare identifier of the venue if known."""

    foursquare_type: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Foursquare type of the venue, if known. (For example, `arts_entertainment/default`,
    `arts_entertainment/aquarium` or `food/icecream`.)."""

    google_place_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Google Places identifier of the venue."""

    google_place_type: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Google Places type of the venue. (See supported types.)."""

    reply_markup: Option[InlineKeyboardMarkup] = field(default=..., converter=From["InlineKeyboardMarkup | None"])
    """Optional. Inline keyboard attached to the message."""

    input_message_content: Option[TypeAliases.InlineInputMessageContent] = field(
        default=...,
        converter=From[
            "InputTextMessageContent | InputRichMessageContent | InputLocationMessageContent | InputVenueMessageContent | InputContactMessageContent | InputInvoiceMessageContent | InputWidgetMessageContent | InputSharedWidgetMessageContent | None"
        ],
    )
    """Optional. Content of the message to be sent instead of the venue."""

    thumbnail_url: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Url of the thumbnail for the result."""

    thumbnail_width: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Thumbnail width."""

    thumbnail_height: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Thumbnail height."""


class InlineQueryResultContact(InlineQueryResult, kw_only=True):
    """Object `InlineQueryResultContact`, see the [documentation](https://core.telegram.org/bots/api#inlinequeryresultcontact).

    Represents a contact with a phone number. By default, this contact will be sent by the user. Alternatively, you can use input_message_content to send a message with the specified content instead of the contact.
    """

    phone_number: str = field()
    """Contact's phone number."""

    first_name: str = field()
    """Contact's first name."""

    type: Literal["contact"] = field(default="contact")
    """Type of the result, must be contact."""

    id: str = field(default_factory=lambda: secrets.token_urlsafe(64))
    """Unique identifier for this result, 1-64 Bytes."""

    last_name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Contact's last name."""

    vcard: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Additional data about the contact in the form of a vCard, 0-2048
    bytes."""

    reply_markup: Option[InlineKeyboardMarkup] = field(default=..., converter=From["InlineKeyboardMarkup | None"])
    """Optional. Inline keyboard attached to the message."""

    input_message_content: Option[TypeAliases.InlineInputMessageContent] = field(
        default=...,
        converter=From[
            "InputTextMessageContent | InputRichMessageContent | InputLocationMessageContent | InputVenueMessageContent | InputContactMessageContent | InputInvoiceMessageContent | InputWidgetMessageContent | InputSharedWidgetMessageContent | None"
        ],
    )
    """Optional. Content of the message to be sent instead of the contact."""

    thumbnail_url: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Url of the thumbnail for the result."""

    thumbnail_width: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Thumbnail width."""

    thumbnail_height: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Thumbnail height."""


class InlineQueryResultGame(InlineQueryResult, kw_only=True):
    """Object `InlineQueryResultGame`, see the [documentation](https://core.telegram.org/bots/api#inlinequeryresultgame).

    Represents a Game.
    """

    game_short_name: str = field()
    """Short name of the game."""

    type: Literal["game"] = field(default="game")
    """Type of the result, must be game."""

    id: str = field(default_factory=lambda: secrets.token_urlsafe(32))
    """Unique identifier for this result, 1-64 bytes."""

    reply_markup: Option[InlineKeyboardMarkup] = field(default=..., converter=From["InlineKeyboardMarkup | None"])
    """Optional. Inline keyboard attached to the message."""


class InlineQueryResultCachedPhoto(InlineQueryResult, kw_only=True):
    """Object `InlineQueryResultCachedPhoto`, see the [documentation](https://core.telegram.org/bots/api#inlinequeryresultcachedphoto).

    Represents a link to a photo stored on the Telegram servers. By default, this photo will be sent by the user with an optional caption. Alternatively, you can use input_message_content to send a message with the specified content instead of the photo.
    """

    photo_file_id: str = field()
    """A valid file identifier of the photo."""

    type: Literal["photo"] = field(default="photo")
    """Type of the result, must be photo."""

    id: str = field(default_factory=lambda: secrets.token_urlsafe(32))
    """Unique identifier for this result, 1-64 bytes."""

    title: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Title for the result."""

    description: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Short description of the result."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Caption of the photo to be sent, 0-1024 characters after entities
    parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the photo caption. See formatting
    options for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    show_caption_above_media: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the caption must be shown above the message media."""

    reply_markup: Option[InlineKeyboardMarkup] = field(default=..., converter=From["InlineKeyboardMarkup | None"])
    """Optional. Inline keyboard attached to the message."""

    input_message_content: Option[TypeAliases.InlineInputMessageContent] = field(
        default=...,
        converter=From[
            "InputTextMessageContent | InputRichMessageContent | InputLocationMessageContent | InputVenueMessageContent | InputContactMessageContent | InputInvoiceMessageContent | InputWidgetMessageContent | InputSharedWidgetMessageContent | None"
        ],
    )
    """Optional. Content of the message to be sent instead of the photo."""


class InlineQueryResultCachedGif(InlineQueryResult, kw_only=True):
    """Object `InlineQueryResultCachedGif`, see the [documentation](https://core.telegram.org/bots/api#inlinequeryresultcachedgif).

    Represents a link to an animated GIF file stored on the Telegram servers. By default, this animated GIF file will be sent by the user with an optional caption. Alternatively, you can use input_message_content to send a message with specified content instead of the animation.
    """

    gif_file_id: str = field()
    """A valid file identifier for the GIF file."""

    type: Literal["gif"] = field(default="gif")
    """Type of the result, must be gif."""

    id: str = field(default_factory=lambda: secrets.token_urlsafe(32))
    """Unique identifier for this result, 1-64 bytes."""

    title: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Title for the result."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Caption of the GIF file to be sent, 0-1024 characters after entities
    parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the caption. See formatting options
    for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    show_caption_above_media: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the caption must be shown above the message media."""

    reply_markup: Option[InlineKeyboardMarkup] = field(default=..., converter=From["InlineKeyboardMarkup | None"])
    """Optional. Inline keyboard attached to the message."""

    input_message_content: Option[TypeAliases.InlineInputMessageContent] = field(
        default=...,
        converter=From[
            "InputTextMessageContent | InputRichMessageContent | InputLocationMessageContent | InputVenueMessageContent | InputContactMessageContent | InputInvoiceMessageContent | InputWidgetMessageContent | InputSharedWidgetMessageContent | None"
        ],
    )
    """Optional. Content of the message to be sent instead of the GIF animation."""


class InlineQueryResultCachedMpeg4Gif(InlineQueryResult, kw_only=True):
    """Object `InlineQueryResultCachedMpeg4Gif`, see the [documentation](https://core.telegram.org/bots/api#inlinequeryresultcachedmpeg4gif).

    Represents a link to a video animation (H.264/MPEG-4 AVC video without sound) stored on the Telegram servers. By default, this animated MPEG-4 file will be sent by the user with an optional caption. Alternatively, you can use input_message_content to send a message with the specified content instead of the animation.
    """

    mpeg4_file_id: str = field()
    """A valid file identifier for the MPEG4 file."""

    type: Literal["mpeg4_gif"] = field(default="mpeg4_gif")
    """Type of the result, must be mpeg4_gif."""

    id: str = field(default_factory=lambda: secrets.token_urlsafe(32))
    """Unique identifier for this result, 1-64 bytes."""

    title: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Title for the result."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Caption of the MPEG-4 file to be sent, 0-1024 characters after
    entities parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the caption. See formatting options
    for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    show_caption_above_media: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the caption must be shown above the message media."""

    reply_markup: Option[InlineKeyboardMarkup] = field(default=..., converter=From["InlineKeyboardMarkup | None"])
    """Optional. Inline keyboard attached to the message."""

    input_message_content: Option[TypeAliases.InlineInputMessageContent] = field(
        default=...,
        converter=From[
            "InputTextMessageContent | InputRichMessageContent | InputLocationMessageContent | InputVenueMessageContent | InputContactMessageContent | InputInvoiceMessageContent | InputWidgetMessageContent | InputSharedWidgetMessageContent | None"
        ],
    )
    """Optional. Content of the message to be sent instead of the video animation."""


class InlineQueryResultCachedSticker(InlineQueryResult, kw_only=True):
    """Object `InlineQueryResultCachedSticker`, see the [documentation](https://core.telegram.org/bots/api#inlinequeryresultcachedsticker).

    Represents a link to a sticker stored on the Telegram servers. By default, this sticker will be sent by the user. Alternatively, you can use input_message_content to send a message with the specified content instead of the sticker.
    """

    sticker_file_id: str = field()
    """A valid file identifier of the sticker."""

    type: Literal["sticker"] = field(default="sticker")
    """Type of the result, must be sticker."""

    id: str = field(default_factory=lambda: secrets.token_urlsafe(32))
    """Unique identifier for this result, 1-64 bytes."""

    reply_markup: Option[InlineKeyboardMarkup] = field(default=..., converter=From["InlineKeyboardMarkup | None"])
    """Optional. Inline keyboard attached to the message."""

    input_message_content: Option[TypeAliases.InlineInputMessageContent] = field(
        default=...,
        converter=From[
            "InputTextMessageContent | InputRichMessageContent | InputLocationMessageContent | InputVenueMessageContent | InputContactMessageContent | InputInvoiceMessageContent | InputWidgetMessageContent | InputSharedWidgetMessageContent | None"
        ],
    )
    """Optional. Content of the message to be sent instead of the sticker."""


class InlineQueryResultCachedDocument(InlineQueryResult, kw_only=True):
    """Object `InlineQueryResultCachedDocument`, see the [documentation](https://core.telegram.org/bots/api#inlinequeryresultcacheddocument).

    Represents a link to a file stored on the Telegram servers. By default, this file will be sent by the user with an optional caption. Alternatively, you can use input_message_content to send a message with the specified content instead of the file.
    """

    title: str = field()
    """Title for the result."""

    document_file_id: str = field()
    """A valid file identifier for the file."""

    type: Literal["document"] = field(default="document")
    """Type of the result, must be document."""

    id: str = field(default_factory=lambda: secrets.token_urlsafe(32))
    """Unique identifier for this result, 1-64 bytes."""

    description: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Short description of the result."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Caption of the document to be sent, 0-1024 characters after entities
    parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the document caption. See formatting
    options for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    reply_markup: Option[InlineKeyboardMarkup] = field(default=..., converter=From["InlineKeyboardMarkup | None"])
    """Optional. Inline keyboard attached to the message."""

    input_message_content: Option[TypeAliases.InlineInputMessageContent] = field(
        default=...,
        converter=From[
            "InputTextMessageContent | InputRichMessageContent | InputLocationMessageContent | InputVenueMessageContent | InputContactMessageContent | InputInvoiceMessageContent | InputWidgetMessageContent | InputSharedWidgetMessageContent | None"
        ],
    )
    """Optional. Content of the message to be sent instead of the file."""


class InlineQueryResultCachedVideo(InlineQueryResult, kw_only=True):
    """Object `InlineQueryResultCachedVideo`, see the [documentation](https://core.telegram.org/bots/api#inlinequeryresultcachedvideo).

    Represents a link to a video file stored on the Telegram servers. By default, this video file will be sent by the user with an optional caption. Alternatively, you can use input_message_content to send a message with the specified content instead of the video.
    """

    video_file_id: str = field()
    """A valid file identifier for the video file."""

    title: str = field()
    """Title for the result."""

    type: Literal["video"] = field(default="video")
    """Type of the result, must be video."""

    id: str = field(default_factory=lambda: secrets.token_urlsafe(32))
    """Unique identifier for this result, 1-64 bytes."""

    description: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Short description of the result."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Caption of the video to be sent, 0-1024 characters after entities
    parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the video caption. See formatting
    options for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    show_caption_above_media: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the caption must be shown above the message media."""

    reply_markup: Option[InlineKeyboardMarkup] = field(default=..., converter=From["InlineKeyboardMarkup | None"])
    """Optional. Inline keyboard attached to the message."""

    input_message_content: Option[TypeAliases.InlineInputMessageContent] = field(
        default=...,
        converter=From[
            "InputTextMessageContent | InputRichMessageContent | InputLocationMessageContent | InputVenueMessageContent | InputContactMessageContent | InputInvoiceMessageContent | InputWidgetMessageContent | InputSharedWidgetMessageContent | None"
        ],
    )
    """Optional. Content of the message to be sent instead of the video."""


class InlineQueryResultCachedVoice(InlineQueryResult, kw_only=True):
    """Object `InlineQueryResultCachedVoice`, see the [documentation](https://core.telegram.org/bots/api#inlinequeryresultcachedvoice).

    Represents a link to a voice message stored on the Telegram servers. By default, this voice message will be sent by the user. Alternatively, you can use input_message_content to send a message with the specified content instead of the voice message.
    """

    voice_file_id: str = field()
    """A valid file identifier for the voice message."""

    title: str = field()
    """Voice message title."""

    type: Literal["voice"] = field(default="voice")
    """Type of the result, must be voice."""

    id: str = field(default_factory=lambda: secrets.token_urlsafe(32))
    """Unique identifier for this result, 1-64 bytes."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Caption, 0-1024 characters after entities parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the voice message caption. See formatting
    options for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    reply_markup: Option[InlineKeyboardMarkup] = field(default=..., converter=From["InlineKeyboardMarkup | None"])
    """Optional. Inline keyboard attached to the message."""

    input_message_content: Option[TypeAliases.InlineInputMessageContent] = field(
        default=...,
        converter=From[
            "InputTextMessageContent | InputRichMessageContent | InputLocationMessageContent | InputVenueMessageContent | InputContactMessageContent | InputInvoiceMessageContent | InputWidgetMessageContent | InputSharedWidgetMessageContent | None"
        ],
    )
    """Optional. Content of the message to be sent instead of the voice message."""


class InlineQueryResultCachedAudio(InlineQueryResult, kw_only=True):
    """Object `InlineQueryResultCachedAudio`, see the [documentation](https://core.telegram.org/bots/api#inlinequeryresultcachedaudio).

    Represents a link to an MP3 audio file stored on the Telegram servers. By default, this audio file will be sent by the user. Alternatively, you can use input_message_content to send a message with the specified content instead of the audio.
    """

    audio_file_id: str = field()
    """A valid file identifier for the audio file."""

    type: Literal["audio"] = field(default="audio")
    """Type of the result, must be audio."""

    id: str = field(default_factory=lambda: secrets.token_urlsafe(32))
    """Unique identifier for this result, 1-64 bytes."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Caption, 0-1024 characters after entities parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the audio caption. See formatting
    options for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    reply_markup: Option[InlineKeyboardMarkup] = field(default=..., converter=From["InlineKeyboardMarkup | None"])
    """Optional. Inline keyboard attached to the message."""

    input_message_content: Option[TypeAliases.InlineInputMessageContent] = field(
        default=...,
        converter=From[
            "InputTextMessageContent | InputRichMessageContent | InputLocationMessageContent | InputVenueMessageContent | InputContactMessageContent | InputInvoiceMessageContent | InputWidgetMessageContent | InputSharedWidgetMessageContent | None"
        ],
    )
    """Optional. Content of the message to be sent instead of the audio."""


class InputTextMessageContent(InputMessageContent, kw_only=True):
    """Object `InputTextMessageContent`, see the [documentation](https://core.telegram.org/bots/api#inputtextmessagecontent).

    Represents the content of a text message to be sent as the result of an inline query.
    """

    message_text: str = field()
    """Text of the message to be sent, 1-4096 characters."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the message text. See formatting
    options for more details."""

    entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in message text, which can
    be specified instead of parse_mode."""

    link_preview_options: Option[LinkPreviewOptions] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("link_preview_options"),
            default=UNSET,
        ),
        converter=From["LinkPreviewOptions | None"],
    )
    """Optional. Link preview generation options for the message."""


class InputRichMessageContent(InputMessageContent, kw_only=True):
    """Object `InputRichMessageContent`, see the [documentation](https://core.telegram.org/bots/api#inputrichmessagecontent).

    Represents the content of a rich message to be sent as the result of an inline query.
    """

    rich_message: InputRichMessage = field()
    """The message to be sent. Only previously uploaded files may be used in the
    message."""


class InputLocationMessageContent(InputMessageContent, kw_only=True):
    """Object `InputLocationMessageContent`, see the [documentation](https://core.telegram.org/bots/api#inputlocationmessagecontent).

    Represents the content of a location message to be sent as the result of an inline query.
    """

    latitude: float = field()
    """Latitude of the location in degrees."""

    longitude: float = field()
    """Longitude of the location in degrees."""

    horizontal_accuracy: Option[float] = field(default=..., converter=From[float | None])
    """Optional. The radius of uncertainty for the location, measured in meters;
    0-1500."""

    live_period: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Period in seconds during which the location can be updated, must
    be between 60 and 86400, or 0x7FFFFFFF for live locations that can be edited
    indefinitely."""

    heading: Option[int] = field(default=..., converter=From[int | None])
    """Optional. For live locations, a direction in which the user is moving, in
    degrees. Must be between 1 and 360 if specified."""

    proximity_alert_radius: Option[int] = field(default=..., converter=From[int | None])
    """Optional. For live locations, a maximum distance for proximity alerts
    about approaching another chat member, in meters. Must be between 1 and
    100000 if specified."""


class InputVenueMessageContent(InputMessageContent, kw_only=True):
    """Object `InputVenueMessageContent`, see the [documentation](https://core.telegram.org/bots/api#inputvenuemessagecontent).

    Represents the content of a venue message to be sent as the result of an inline query.
    """

    latitude: float = field()
    """Latitude of the venue in degrees."""

    longitude: float = field()
    """Longitude of the venue in degrees."""

    title: str = field()
    """Name of the venue."""

    address: str = field()
    """Address of the venue."""

    foursquare_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Foursquare identifier of the venue, if known."""

    foursquare_type: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Foursquare type of the venue, if known. (For example, `arts_entertainment/default`,
    `arts_entertainment/aquarium` or `food/icecream`.)."""

    google_place_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Google Places identifier of the venue."""

    google_place_type: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Google Places type of the venue. (See supported types.)."""


class InputContactMessageContent(InputMessageContent, kw_only=True):
    """Object `InputContactMessageContent`, see the [documentation](https://core.telegram.org/bots/api#inputcontactmessagecontent).

    Represents the content of a contact message to be sent as the result of an inline query.
    """

    phone_number: str = field()
    """Contact's phone number."""

    first_name: str = field()
    """Contact's first name."""

    last_name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Contact's last name."""

    vcard: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Additional data about the contact in the form of a vCard, 0-2048
    bytes."""


class InputInvoiceMessageContent(InputMessageContent, kw_only=True):
    """Object `InputInvoiceMessageContent`, see the [documentation](https://core.telegram.org/bots/api#inputinvoicemessagecontent).

    Represents the content of an invoice message to be sent as the result of an inline query.
    """

    title: str = field()
    """Product name, 1-32 characters."""

    description: str = field()
    """Product description, 1-255 characters."""

    payload: str = field()
    """Bot-defined invoice payload, 1-128 bytes. This will not be displayed to
    the user, use it for your internal processes."""

    currency: Currency = field()
    """Three-letter ISO 4217 currency code, see more on currencies. Pass `XTR`
    for payments in Telegram Stars."""

    prices: list[LabeledPrice] = field()
    """Price breakdown, a JSON-serialized list of components (e.g. product price,
    tax, discount, delivery cost, delivery tax, bonus, etc.). Must contain
    exactly one item for payments in Telegram Stars."""

    provider_token: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Payment provider token, obtained via @BotFather. Pass an empty
    string for payments in Telegram Stars."""

    max_tip_amount: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The maximum accepted amount for tips in the smallest units of
    the currency (integer, not float/double). For example, for a maximum tip
    of US$ 1.45 pass max_tip_amount = 145. See the exp parameter in currencies.json,
    it shows the number of digits past the decimal point for each currency (2
    for the majority of currencies). Defaults to 0. Not supported for payments
    in Telegram Stars."""

    suggested_tip_amounts: Option[list[int]] = field(default=..., converter=From[list[int] | None])
    """Optional. A JSON-serialized Array of suggested amounts of tip in the smallest
    units of the currency (integer, not float/double). At most 4 suggested
    tip amounts can be specified. The suggested tip amounts must be positive,
    passed in a strictly increased order and must not exceed max_tip_amount."""

    provider_data: Option[str] = field(default=..., converter=From[str | None])
    """Optional. A JSON-serialized object for data about the invoice, which will
    be shared with the payment provider. A detailed description of the required
    fields should be provided by the payment provider."""

    photo_url: Option[str] = field(default=..., converter=From[str | None])
    """Optional. URL of the product photo for the invoice. Can be a photo of the goods
    or a marketing image for a service."""

    photo_size: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Photo size in bytes."""

    photo_width: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Photo width."""

    photo_height: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Photo height."""

    need_name: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if you require the user's full name to complete the order.
    Ignored for payments in Telegram Stars."""

    need_phone_number: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if you require the user's phone number to complete the
    order. Ignored for payments in Telegram Stars."""

    need_email: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if you require the user's email address to complete
    the order. Ignored for payments in Telegram Stars."""

    need_shipping_address: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if you require the user's shipping address to complete
    the order. Ignored for payments in Telegram Stars."""

    send_phone_number_to_provider: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the user's phone number should be sent to the provider.
    Ignored for payments in Telegram Stars."""

    send_email_to_provider: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the user's email address should be sent to the provider.
    Ignored for payments in Telegram Stars."""

    is_flexible: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the final price depends on the shipping method. Ignored
    for payments in Telegram Stars."""


class InputWidgetMessageContent(InputMessageContent, kw_only=True):
    """Object `InputWidgetMessageContent`, see the [documentation](https://core.telegram.org/bots/api#inputwidgetmessagecontent).

    Represents the content of a message with an HTML widget to be sent as the result of an inline query. Currently, widgets can't be sent in response to inline queries in the production environment.
    """

    html: str = field()
    """HTML code of the widget, 1-32768 bytes. The code must not exceed 4096 bytes
    when compressed by zlib with the maximum compression level."""

    width: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Width of the widget in logical pixels; omit if the widget must
    occupy the whole width of the message bubble. The width is clamped by the
    app to the range from 200 to the maximum width of the message bubble."""

    height: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Height of the widget in logical pixels; omit if the height of the
    widget isn't fixed. The height is clamped by the app to the range 50-600."""

    public_data: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Public data of the widget, 0-1024 bytes, which will be available
    wherever the widget is shown. If the widget is shared, then all messages
    with it will have the same public data."""

    chat_data: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Data of the widget, which is specific to the message, 0-1024 bytes."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Widget caption, 0-1024 characters after entities parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the widget caption. See formatting
    options for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    show_caption_above_media: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the caption must be shown above the widget."""

    allow_queries: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True to allow the widget to send queries to the bot."""

    is_shared: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True to create a shared widget. Each message sent from the
    result creates a separate shared widget, whose identifier is received
    by the bot only in the field widget_id of queries from the widget. To send
    an existing shared widget in response to an inline query, use InputSharedWidgetMessageContent
    instead."""


class InputSharedWidgetMessageContent(InputMessageContent, kw_only=True):
    """Object `InputSharedWidgetMessageContent`, see the [documentation](https://core.telegram.org/bots/api#inputsharedwidgetmessagecontent).

    Represents the content of a message with a shared widget to be sent as the result of an inline query. Currently, widgets can't be sent in response to inline queries in the production environment.
    """

    widget_id: str = field()
    """Unique identifier of the shared widget created by the bot."""

    chat_data: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Data of the widget, which is specific to the message, 0-1024 bytes."""

    caption: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Widget caption, 0-1024 characters after entities parsing."""

    parse_mode: Option[str] = field(
        default_factory=DefaultFactory(
            on_init=default_parameter_as_option_for_field("parse_mode"),
            default=UNSET,
        ),
        converter=From[str | None],
    )
    """Optional. Mode for parsing entities in the widget caption. See formatting
    options for more details."""

    caption_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. List of special entities that appear in the caption, which can
    be specified instead of parse_mode."""

    show_caption_above_media: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. Pass True if the caption must be shown above the widget."""


class ChosenInlineResult(Model, kw_only=True):
    """Object `ChosenInlineResult`, see the [documentation](https://core.telegram.org/bots/api#choseninlineresult).

    Represents a result of an inline query that was chosen by the user and sent to their chat partner.
    Note: It is necessary to enable inline feedback via @BotFather or using the parameter inline_feedback_share_denominator of the method setMySettings in order to receive these objects in updates.
    """

    result_id: str = field()
    """The unique identifier for the result that was chosen."""

    from_: User = field()
    """The user that chose the result."""

    query: str = field()
    """The query that was used to obtain the result."""

    location: Option[Location] = field(default=..., converter=From["Location | None"])
    """Optional. Sender location, only for bots that enabled user location requests
    via @BotFather or using the parameter needs_inline_query_location of
    the method setMySettings."""

    inline_message_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Identifier of the sent inline message. Available only if there
    is an inline keyboard attached to the message. Will be also received in callback
    queries and can be used to edit the message."""


class LabeledPrice(Model, kw_only=True):
    """Object `LabeledPrice`, see the [documentation](https://core.telegram.org/bots/api#labeledprice).

    This object represents a portion of the price for goods or services.
    """

    label: str = field()
    """Portion label."""

    amount: int = field()
    """Price of the product in the smallest units of the currency (integer, not
    float/double). For example, for a price of US$ 1.45 pass amount = 145. See
    the exp parameter in currencies.json, it shows the number of digits past
    the decimal point for each currency (2 for the majority of currencies)."""


class Invoice(Model, kw_only=True):
    """Object `Invoice`, see the [documentation](https://core.telegram.org/bots/api#invoice).

    This object contains basic information about an invoice.
    """

    title: str = field()
    """Product name."""

    description: str = field()
    """Product description."""

    start_parameter: str = field()
    """Unique bot deep-linking parameter that can be used to generate this invoice."""

    currency: Currency = field()
    """Three-letter ISO 4217 currency code, or `XTR` for payments in Telegram
    Stars."""

    total_amount: int = field()
    """Total price in the smallest units of the currency (integer, not float/double).
    For example, for a price of US$ 1.45 pass amount = 145. See the exp parameter
    in currencies.json, it shows the number of digits past the decimal point
    for each currency (2 for the majority of currencies)."""


class ShippingAddress(Model, kw_only=True):
    """Object `ShippingAddress`, see the [documentation](https://core.telegram.org/bots/api#shippingaddress).

    This object represents a shipping address.
    """

    country_code: str = field()
    """Two-letter ISO 3166-1 alpha-2 country code."""

    state: str = field()
    """State, if applicable."""

    city: str = field()
    """City."""

    street_line1: str = field()
    """First line for the address."""

    street_line2: str = field()
    """Second line for the address."""

    post_code: str = field()
    """Address post code."""


class OrderInfo(Model, kw_only=True):
    """Object `OrderInfo`, see the [documentation](https://core.telegram.org/bots/api#orderinfo).

    This object represents information about an order.
    """

    name: Option[str] = field(default=..., converter=From[str | None])
    """Optional. User name."""

    phone_number: Option[str] = field(default=..., converter=From[str | None])
    """Optional. User's phone number."""

    email: Option[str] = field(default=..., converter=From[str | None])
    """Optional. User email."""

    shipping_address: Option[ShippingAddress] = field(default=..., converter=From["ShippingAddress | None"])
    """Optional. User shipping address."""


class ShippingOption(Model, kw_only=True):
    """Object `ShippingOption`, see the [documentation](https://core.telegram.org/bots/api#shippingoption).

    This object represents one shipping option.
    """

    id: str = field()
    """Shipping option identifier."""

    title: str = field()
    """Option title."""

    prices: list[LabeledPrice] = field()
    """List of price portions."""


class SuccessfulPayment(Model, kw_only=True):
    """Object `SuccessfulPayment`, see the [documentation](https://core.telegram.org/bots/api#successfulpayment).

    This object contains basic information about a successful payment. Note that if the buyer initiates a chargeback with the relevant payment provider following this transaction, the funds may be debited from your balance. This is outside of Telegram's control.
    """

    currency: Currency = field()
    """Three-letter ISO 4217 currency code, or `XTR` for payments in Telegram
    Stars."""

    total_amount: int = field()
    """Total price in the smallest units of the currency (integer, not float/double).
    For example, for a price of US$ 1.45 pass amount = 145. See the exp parameter
    in currencies.json, it shows the number of digits past the decimal point
    for each currency (2 for the majority of currencies)."""

    invoice_payload: str = field()
    """Bot-specified invoice payload."""

    telegram_payment_charge_id: str = field()
    """Telegram payment identifier."""

    provider_payment_charge_id: str = field()
    """Provider payment identifier."""

    subscription_expiration_date: Option[datetime] = field(default=..., converter=From[datetime | int | None])
    """Optional. Expiration date of the subscription, in Unix time; for recurring
    payments only."""

    is_recurring: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the payment is a recurring payment for a subscription."""

    is_first_recurring: Option[bool] = field(default=..., converter=From[bool | None])
    """Optional. True, if the payment is the first payment for a subscription."""

    shipping_option_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Identifier of the shipping option chosen by the user."""

    order_info: Option[OrderInfo] = field(default=..., converter=From["OrderInfo | None"])
    """Optional. Order information provided by the user."""


class RefundedPayment(Model, kw_only=True):
    """Object `RefundedPayment`, see the [documentation](https://core.telegram.org/bots/api#refundedpayment).

    This object contains basic information about a refunded payment.
    """

    currency: Literal[Currency.XTR] = field()
    """Three-letter ISO 4217 currency code, or `XTR` for payments in Telegram
    Stars. Currently, always `XTR`."""

    total_amount: int = field()
    """Total refunded price in the smallest units of the currency (integer, not
    float/double). For example, for a price of US$ 1.45, total_amount = 145.
    See the exp parameter in currencies.json, it shows the number of digits
    past the decimal point for each currency (2 for the majority of currencies)."""

    invoice_payload: str = field()
    """Bot-specified invoice payload."""

    telegram_payment_charge_id: str = field()
    """Telegram payment identifier."""

    provider_payment_charge_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Provider payment identifier."""


class ShippingQuery(Model, kw_only=True):
    """Object `ShippingQuery`, see the [documentation](https://core.telegram.org/bots/api#shippingquery).

    This object contains information about an incoming shipping query.
    """

    id: str = field()
    """Unique query identifier."""

    from_: User = field()
    """User who sent the query."""

    invoice_payload: str = field()
    """Bot-specified invoice payload."""

    shipping_address: ShippingAddress = field()
    """User specified shipping address."""


class PreCheckoutQuery(Model, kw_only=True):
    """Object `PreCheckoutQuery`, see the [documentation](https://core.telegram.org/bots/api#precheckoutquery).

    This object contains information about an incoming pre-checkout query.
    """

    id: str = field()
    """Unique query identifier."""

    from_: User = field()
    """User who sent the query."""

    currency: Currency = field()
    """Three-letter ISO 4217 currency code, or `XTR` for payments in Telegram
    Stars."""

    total_amount: int = field()
    """Total price in the smallest units of the currency (integer, not float/double).
    For example, for a price of US$ 1.45 pass amount = 145. See the exp parameter
    in currencies.json, it shows the number of digits past the decimal point
    for each currency (2 for the majority of currencies)."""

    invoice_payload: str = field()
    """Bot-specified invoice payload."""

    shipping_option_id: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Identifier of the shipping option chosen by the user."""

    order_info: Option[OrderInfo] = field(default=..., converter=From["OrderInfo | None"])
    """Optional. Order information provided by the user."""


class PaidMediaPurchased(Model, kw_only=True):
    """Object `PaidMediaPurchased`, see the [documentation](https://core.telegram.org/bots/api#paidmediapurchased).

    This object contains information about a paid media purchase.
    """

    from_: User = field()
    """User who purchased the media."""

    paid_media_payload: str = field()
    """Bot-specified paid media payload."""


class RevenueWithdrawalStatePending(RevenueWithdrawalState, kw_only=True):
    """Object `RevenueWithdrawalStatePending`, see the [documentation](https://core.telegram.org/bots/api#revenuewithdrawalstatepending).

    The withdrawal is in progress.
    """

    type: Literal["pending"] = field(default="pending")
    """Type of the state, always `pending`."""


class RevenueWithdrawalStateSucceeded(RevenueWithdrawalState, kw_only=True):
    """Object `RevenueWithdrawalStateSucceeded`, see the [documentation](https://core.telegram.org/bots/api#revenuewithdrawalstatesucceeded).

    The withdrawal succeeded.
    """

    date: datetime = field(converter=From[datetime | int])
    """Date the withdrawal was completed in Unix time."""

    url: str = field()
    """An HTTPS URL that can be used to see transaction details."""

    type: Literal["succeeded"] = field(default="succeeded")
    """Type of the state, always `succeeded`."""


class RevenueWithdrawalStateFailed(RevenueWithdrawalState, kw_only=True):
    """Object `RevenueWithdrawalStateFailed`, see the [documentation](https://core.telegram.org/bots/api#revenuewithdrawalstatefailed).

    The withdrawal failed and the transaction was refunded.
    """

    type: Literal["failed"] = field(default="failed")
    """Type of the state, always `failed`."""


class AffiliateInfo(Model, kw_only=True):
    """Object `AffiliateInfo`, see the [documentation](https://core.telegram.org/bots/api#affiliateinfo).

    Contains information about the affiliate that received a commission via this transaction.
    """

    commission_per_mille: int = field()
    """The number of Telegram Stars received by the affiliate for each 1000 Telegram
    Stars received by the bot from referred users."""

    amount: int = field()
    """Integer amount of Telegram Stars received by the affiliate from the transaction,
    rounded to 0; can be negative for refunds."""

    affiliate_user: Option[User] = field(default=..., converter=From["User | None"])
    """Optional. The bot or the user that received an affiliate commission if it
    was received by a bot or a user."""

    affiliate_chat: Option[Chat] = field(default=..., converter=From["Chat | None"])
    """Optional. The chat that received an affiliate commission if it was received
    by a chat."""

    nanostar_amount: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The number of 1/1000000000 shares of Telegram Stars received
    by the affiliate; from -999999999 to 999999999; can be negative for refunds."""


class TransactionPartnerUser(TransactionPartner, kw_only=True):
    """Object `TransactionPartnerUser`, see the [documentation](https://core.telegram.org/bots/api#transactionpartneruser).

    Describes a transaction with a user.
    """

    transaction_type: TransactionPartnerUserTransactionType = field()
    """Type of the transaction, currently one of `invoice_payment` for payments
    via invoices, `paid_media_payment` for payments for paid media, `gift_purchase`
    for gifts sent by the bot, `premium_purchase` for Telegram Premium subscriptions
    gifted by the bot, `business_account_transfer` for direct transfers
    from managed business accounts."""

    user: User = field()
    """Information about the user."""

    type: Literal["user"] = field(default="user")
    """Type of the transaction partner, always `user`."""

    affiliate: Option[AffiliateInfo] = field(default=..., converter=From["AffiliateInfo | None"])
    """Optional. Information about the affiliate that received a commission
    via this transaction. Can be available only for `invoice_payment` and
    `paid_media_payment` transactions."""

    invoice_payload: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Bot-specified invoice payload. Can be available only for `invoice_payment`
    transactions."""

    subscription_period: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The duration of the paid subscription. Can be available only
    for `invoice_payment` transactions."""

    paid_media: Option[list[Sum[PaidMediaLivePhoto, PaidMediaPhoto, PaidMediaPreview, PaidMediaVideo]]] = field(
        default=...,
        converter=From[list["PaidMediaLivePhoto | PaidMediaPhoto | PaidMediaPreview | PaidMediaVideo"] | None],
    )
    """Optional. Information about the paid media bought by the user; for `paid_media_payment`
    transactions only."""

    paid_media_payload: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Bot-specified paid media payload. Can be available only for
    `paid_media_payment` transactions."""

    gift: Option[Gift] = field(default=..., converter=From["Gift | None"])
    """Optional. The gift sent to the user by the bot; for `gift_purchase` transactions
    only."""

    premium_subscription_duration: Option[int] = field(default=..., converter=From[int | None])
    """Optional. Number of months the gifted Telegram Premium subscription will
    be active for; for `premium_purchase` transactions only."""


class TransactionPartnerChat(TransactionPartner, kw_only=True):
    """Object `TransactionPartnerChat`, see the [documentation](https://core.telegram.org/bots/api#transactionpartnerchat).

    Describes a transaction with a chat.
    """

    chat: Chat = field()
    """Information about the chat."""

    type: Literal["chat"] = field(default="chat")
    """Type of the transaction partner, always `chat`."""

    gift: Option[Gift] = field(default=..., converter=From["Gift | None"])
    """Optional. The gift sent to the chat by the bot."""


class TransactionPartnerAffiliateProgram(TransactionPartner, kw_only=True):
    """Object `TransactionPartnerAffiliateProgram`, see the [documentation](https://core.telegram.org/bots/api#transactionpartneraffiliateprogram).

    Describes the affiliate program that issued the affiliate commission received via this transaction.
    """

    commission_per_mille: int = field()
    """The number of Telegram Stars received by the bot for each 1000 Telegram Stars
    received by the affiliate program sponsor from referred users."""

    type: Literal["affiliate_program"] = field(default="affiliate_program")
    """Type of the transaction partner, always `affiliate_program`."""

    sponsor_user: Option[User] = field(default=..., converter=From["User | None"])
    """Optional. Information about the bot that sponsored the affiliate program."""


class TransactionPartnerFragment(TransactionPartner, kw_only=True):
    """Object `TransactionPartnerFragment`, see the [documentation](https://core.telegram.org/bots/api#transactionpartnerfragment).

    Describes a withdrawal transaction with Fragment.
    """

    type: Literal["fragment"] = field(default="fragment")
    """Type of the transaction partner, always `fragment`."""

    withdrawal_state: Option[
        Sum[RevenueWithdrawalStatePending, RevenueWithdrawalStateSucceeded, RevenueWithdrawalStateFailed]
    ] = field(
        default=...,
        converter=From[
            "RevenueWithdrawalStatePending | RevenueWithdrawalStateSucceeded | RevenueWithdrawalStateFailed | None"
        ],
    )
    """Optional. State of the transaction if the transaction is outgoing."""


class TransactionPartnerTelegramAds(TransactionPartner, kw_only=True):
    """Object `TransactionPartnerTelegramAds`, see the [documentation](https://core.telegram.org/bots/api#transactionpartnertelegramads).

    Describes a withdrawal transaction to the Telegram Ads platform.
    """

    type: Literal["telegram_ads"] = field(default="telegram_ads")
    """Type of the transaction partner, always `telegram_ads`."""


class TransactionPartnerTelegramApi(TransactionPartner, kw_only=True):
    """Object `TransactionPartnerTelegramApi`, see the [documentation](https://core.telegram.org/bots/api#transactionpartnertelegramapi).

    Describes a transaction with payment for paid broadcasting.
    """

    request_count: int = field()
    """The number of successful requests that exceeded regular limits and were
    therefore billed."""

    type: Literal["telegram_api"] = field(default="telegram_api")
    """Type of the transaction partner, always `telegram_api`."""


class TransactionPartnerOther(TransactionPartner, kw_only=True):
    """Object `TransactionPartnerOther`, see the [documentation](https://core.telegram.org/bots/api#transactionpartnerother).

    Describes a transaction with an unknown source or recipient.
    """

    type: Literal["other"] = field(default="other")
    """Type of the transaction partner, always `other`."""


class StarTransaction(Model, kw_only=True):
    """Object `StarTransaction`, see the [documentation](https://core.telegram.org/bots/api#startransaction).

    Describes a Telegram Star transaction. Note that if the buyer initiates a chargeback with the payment provider from whom they acquired Stars (e.g., Apple, Google) following this transaction, the refunded Stars will be deducted from the bot's balance. This is outside of Telegram's control.
    """

    id: str = field()
    """Unique identifier of the transaction. Coincides with the identifier of
    the original transaction for refund transactions. Coincides with SuccessfulPayment.telegram_payment_charge_id
    for successful incoming payments from users."""

    amount: int = field()
    """Integer amount of Telegram Stars transferred by the transaction."""

    date: datetime = field(converter=From[datetime | int])
    """Date the transaction was created in Unix time."""

    nanostar_amount: Option[int] = field(default=..., converter=From[int | None])
    """Optional. The number of 1/1000000000 shares of Telegram Stars transferred
    by the transaction; from 0 to 999999999."""

    source: Option[TypeAliases.TransactionPartner] = field(
        default=...,
        converter=From[
            "TransactionPartnerUser | TransactionPartnerChat | TransactionPartnerAffiliateProgram | TransactionPartnerFragment | TransactionPartnerTelegramAds | TransactionPartnerTelegramApi | TransactionPartnerOther | None"
        ],
    )
    """Optional. Source of an incoming transaction (e.g., a user purchasing goods
    or services, Fragment refunding a failed withdrawal). Only for incoming
    transactions."""

    receiver: Option[TypeAliases.TransactionPartner] = field(
        default=...,
        converter=From[
            "TransactionPartnerUser | TransactionPartnerChat | TransactionPartnerAffiliateProgram | TransactionPartnerFragment | TransactionPartnerTelegramAds | TransactionPartnerTelegramApi | TransactionPartnerOther | None"
        ],
    )
    """Optional. Receiver of an outgoing transaction (e.g., a user for a purchase
    refund, Fragment for a withdrawal). Only for outgoing transactions."""


class StarTransactions(Model, kw_only=True):
    """Object `StarTransactions`, see the [documentation](https://core.telegram.org/bots/api#startransactions).

    Contains a list of Telegram Star transactions.
    """

    transactions: list[StarTransaction] = field()
    """The list of transactions."""


class PassportData(Model, kw_only=True):
    """Object `PassportData`, see the [documentation](https://core.telegram.org/bots/api#passportdata).

    Describes Telegram Passport data shared with the bot by the user.
    """

    data: list[EncryptedPassportElement] = field()
    """Array with information about documents and other Telegram Passport elements
    that was shared with the bot."""

    credentials: EncryptedCredentials = field()
    """Encrypted credentials required to decrypt the data."""


class PassportFile(Model, kw_only=True):
    """Object `PassportFile`, see the [documentation](https://core.telegram.org/bots/api#passportfile).

    This object represents a file uploaded to Telegram Passport. Currently all Telegram Passport files are in JPEG format when decrypted and don't exceed 10MB.
    """

    file_id: str = field()
    """Identifier for this file, which can be used to download or reuse the file."""

    file_unique_id: str = field()
    """Unique identifier for this file, which is supposed to be the same over time
    and for different bots. Can't be used to download or reuse the file."""

    file_size: int = field()
    """File size in bytes."""

    file_date: datetime = field(converter=From[datetime | int])
    """Unix time when the file was uploaded."""


class EncryptedPassportElement(Model, kw_only=True):
    """Object `EncryptedPassportElement`, see the [documentation](https://core.telegram.org/bots/api#encryptedpassportelement).

    Describes documents or other Telegram Passport elements shared with the bot by the user.
    """

    type: EncryptedPassportElementType = field()
    """Element type. One of `personal_details`, `passport`, `driver_license`,
    `identity_card`, `internal_passport`, `address`, `utility_bill`,
    `bank_statement`, `rental_agreement`, `passport_registration`,
    `temporary_registration`, `phone_number`, `email`."""

    hash: str = field()
    """Base64-encoded element hash for using in PassportElementErrorUnspecified."""

    data: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Base64-encoded encrypted Telegram Passport element data provided
    by the user; available only for `personal_details`, `passport`, `driver_license`,
    `identity_card`, `internal_passport` and `address` types. Can be decrypted
    and verified using the accompanying EncryptedCredentials."""

    phone_number: Option[str] = field(default=..., converter=From[str | None])
    """Optional. User's verified phone number; available only for `phone_number`
    type."""

    email: Option[str] = field(default=..., converter=From[str | None])
    """Optional. User's verified email address; available only for `email` type."""

    files: Option[list[PassportFile]] = field(default=..., converter=From[list["PassportFile"] | None])
    """Optional. Array of encrypted files with documents provided by the user;
    available only for `utility_bill`, `bank_statement`, `rental_agreement`,
    `passport_registration` and `temporary_registration` types. Files
    can be decrypted and verified using the accompanying EncryptedCredentials."""

    front_side: Option[PassportFile] = field(default=..., converter=From["PassportFile | None"])
    """Optional. Encrypted file with the front side of the document, provided
    by the user; available only for `passport`, `driver_license`, `identity_card`
    and `internal_passport`. The file can be decrypted and verified using
    the accompanying EncryptedCredentials."""

    reverse_side: Option[PassportFile] = field(default=..., converter=From["PassportFile | None"])
    """Optional. Encrypted file with the reverse side of the document, provided
    by the user; available only for `driver_license` and `identity_card`.
    The file can be decrypted and verified using the accompanying EncryptedCredentials."""

    selfie: Option[PassportFile] = field(default=..., converter=From["PassportFile | None"])
    """Optional. Encrypted file with the selfie of the user holding a document,
    provided by the user; available if requested for `passport`, `driver_license`,
    `identity_card` and `internal_passport`. The file can be decrypted and
    verified using the accompanying EncryptedCredentials."""

    translation: Option[list[PassportFile]] = field(default=..., converter=From[list["PassportFile"] | None])
    """Optional. Array of encrypted files with translated versions of documents
    provided by the user; available if requested for `passport`, `driver_license`,
    `identity_card`, `internal_passport`, `utility_bill`, `bank_statement`,
    `rental_agreement`, `passport_registration` and `temporary_registration`
    types. Files can be decrypted and verified using the accompanying EncryptedCredentials."""


class EncryptedCredentials(Model, kw_only=True):
    """Object `EncryptedCredentials`, see the [documentation](https://core.telegram.org/bots/api#encryptedcredentials).

    Describes data required for decrypting and authenticating EncryptedPassportElement. See the Telegram Passport Documentation for a complete description of the data decryption and authentication processes.
    """

    data: str = field()
    """Base64-encoded encrypted JSON-serialized data with unique user's payload,
    data hashes and secrets required for EncryptedPassportElement decryption
    and authentication."""

    hash: str = field()
    """Base64-encoded data hash for data authentication."""

    secret: str = field()
    """Base64-encoded secret, encrypted with the bot's public RSA key, required
    for data decryption."""


class PassportElementErrorDataField(PassportElementError, kw_only=True):
    """Object `PassportElementErrorDataField`, see the [documentation](https://core.telegram.org/bots/api#passportelementerrordatafield).

    Represents an issue in one of the data fields that was provided by the user. The error is considered resolved when the field's value changes.
    """

    field_name: str = field()
    """Name of the data field which has the error."""

    data_hash: str = field()
    """Base64-encoded data hash."""

    message: str = field()
    """Error message."""

    source: Literal["data"] = field(default="data")
    """Error source, must be data."""

    type: Literal[
        EncryptedPassportElementType.PERSONAL_DETAILS,
        EncryptedPassportElementType.PASSPORT,
        EncryptedPassportElementType.DRIVER_LICENSE,
        EncryptedPassportElementType.IDENTITY_CARD,
        EncryptedPassportElementType.INTERNAL_PASSPORT,
        EncryptedPassportElementType.ADDRESS,
    ] = field(default=EncryptedPassportElementType.PERSONAL_DETAILS)
    """The section of the user's Telegram Passport which has the error, one of `personal_details`,
    `passport`, `driver_license`, `identity_card`, `internal_passport`,
    `address`."""


class PassportElementErrorFrontSide(PassportElementError, kw_only=True):
    """Object `PassportElementErrorFrontSide`, see the [documentation](https://core.telegram.org/bots/api#passportelementerrorfrontside).

    Represents an issue with the front side of a document. The error is considered resolved when the file with the front side of the document changes.
    """

    file_hash: str = field()
    """Base64-encoded hash of the file with the front side of the document."""

    message: str = field()
    """Error message."""

    source: Literal["front_side"] = field(default="front_side")
    """Error source, must be front_side."""

    type: Literal[
        EncryptedPassportElementType.PASSPORT,
        EncryptedPassportElementType.DRIVER_LICENSE,
        EncryptedPassportElementType.IDENTITY_CARD,
        EncryptedPassportElementType.INTERNAL_PASSPORT,
    ] = field(default=EncryptedPassportElementType.PASSPORT)
    """The section of the user's Telegram Passport which has the issue, one of `passport`,
    `driver_license`, `identity_card`, `internal_passport`."""


class PassportElementErrorReverseSide(PassportElementError, kw_only=True):
    """Object `PassportElementErrorReverseSide`, see the [documentation](https://core.telegram.org/bots/api#passportelementerrorreverseside).

    Represents an issue with the reverse side of a document. The error is considered resolved when the file with reverse side of the document changes.
    """

    file_hash: str = field()
    """Base64-encoded hash of the file with the reverse side of the document."""

    message: str = field()
    """Error message."""

    source: Literal["reverse_side"] = field(default="reverse_side")
    """Error source, must be reverse_side."""

    type: Literal[EncryptedPassportElementType.DRIVER_LICENSE, EncryptedPassportElementType.IDENTITY_CARD] = field(
        default=EncryptedPassportElementType.DRIVER_LICENSE
    )
    """The section of the user's Telegram Passport which has the issue, one of `driver_license`,
    `identity_card`."""


class PassportElementErrorSelfie(PassportElementError, kw_only=True):
    """Object `PassportElementErrorSelfie`, see the [documentation](https://core.telegram.org/bots/api#passportelementerrorselfie).

    Represents an issue with the selfie with a document. The error is considered resolved when the file with the selfie changes.
    """

    file_hash: str = field()
    """Base64-encoded hash of the file with the selfie."""

    message: str = field()
    """Error message."""

    source: Literal["selfie"] = field(default="selfie")
    """Error source, must be selfie."""

    type: Literal[
        EncryptedPassportElementType.PASSPORT,
        EncryptedPassportElementType.DRIVER_LICENSE,
        EncryptedPassportElementType.IDENTITY_CARD,
        EncryptedPassportElementType.INTERNAL_PASSPORT,
    ] = field(default=EncryptedPassportElementType.PASSPORT)
    """The section of the user's Telegram Passport which has the issue, one of `passport`,
    `driver_license`, `identity_card`, `internal_passport`."""


class PassportElementErrorFile(PassportElementError, kw_only=True):
    """Object `PassportElementErrorFile`, see the [documentation](https://core.telegram.org/bots/api#passportelementerrorfile).

    Represents an issue with a document scan. The error is considered resolved when the file with the document scan changes.
    """

    file_hash: str = field()
    """Base64-encoded file hash."""

    message: str = field()
    """Error message."""

    source: Literal["file"] = field(default="file")
    """Error source, must be file."""

    type: Literal[
        EncryptedPassportElementType.UTILITY_BILL,
        EncryptedPassportElementType.BANK_STATEMENT,
        EncryptedPassportElementType.RENTAL_AGREEMENT,
        EncryptedPassportElementType.PASSPORT_REGISTRATION,
        EncryptedPassportElementType.TEMPORARY_REGISTRATION,
    ] = field(default=EncryptedPassportElementType.UTILITY_BILL)
    """The section of the user's Telegram Passport which has the issue, one of `utility_bill`,
    `bank_statement`, `rental_agreement`, `passport_registration`,
    `temporary_registration`."""


class PassportElementErrorFiles(PassportElementError, kw_only=True):
    """Object `PassportElementErrorFiles`, see the [documentation](https://core.telegram.org/bots/api#passportelementerrorfiles).

    Represents an issue with a list of scans. The error is considered resolved when the list of files containing the scans changes.
    """

    file_hashes: list[str] = field()
    """List of base64-encoded file hashes."""

    message: str = field()
    """Error message."""

    source: Literal["files"] = field(default="files")
    """Error source, must be files."""

    type: Literal[
        EncryptedPassportElementType.UTILITY_BILL,
        EncryptedPassportElementType.BANK_STATEMENT,
        EncryptedPassportElementType.RENTAL_AGREEMENT,
        EncryptedPassportElementType.PASSPORT_REGISTRATION,
        EncryptedPassportElementType.TEMPORARY_REGISTRATION,
    ] = field(default=EncryptedPassportElementType.UTILITY_BILL)
    """The section of the user's Telegram Passport which has the issue, one of `utility_bill`,
    `bank_statement`, `rental_agreement`, `passport_registration`,
    `temporary_registration`."""


class PassportElementErrorTranslationFile(PassportElementError, kw_only=True):
    """Object `PassportElementErrorTranslationFile`, see the [documentation](https://core.telegram.org/bots/api#passportelementerrortranslationfile).

    Represents an issue with one of the files that constitute the translation of a document. The error is considered resolved when the file changes.
    """

    file_hash: str = field()
    """Base64-encoded file hash."""

    message: str = field()
    """Error message."""

    source: Literal["translation_file"] = field(default="translation_file")
    """Error source, must be translation_file."""

    type: Literal[
        EncryptedPassportElementType.PASSPORT,
        EncryptedPassportElementType.DRIVER_LICENSE,
        EncryptedPassportElementType.IDENTITY_CARD,
        EncryptedPassportElementType.INTERNAL_PASSPORT,
        EncryptedPassportElementType.UTILITY_BILL,
        EncryptedPassportElementType.BANK_STATEMENT,
        EncryptedPassportElementType.RENTAL_AGREEMENT,
        EncryptedPassportElementType.PASSPORT_REGISTRATION,
        EncryptedPassportElementType.TEMPORARY_REGISTRATION,
    ] = field(default=EncryptedPassportElementType.PASSPORT)
    """Type of element of the user's Telegram Passport which has the issue, one
    of `passport`, `driver_license`, `identity_card`, `internal_passport`,
    `utility_bill`, `bank_statement`, `rental_agreement`, `passport_registration`,
    `temporary_registration`."""


class PassportElementErrorTranslationFiles(PassportElementError, kw_only=True):
    """Object `PassportElementErrorTranslationFiles`, see the [documentation](https://core.telegram.org/bots/api#passportelementerrortranslationfiles).

    Represents an issue with the translated version of a document. The error is considered resolved when a file with the document translation change.
    """

    file_hashes: list[str] = field()
    """List of base64-encoded file hashes."""

    message: str = field()
    """Error message."""

    source: Literal["translation_files"] = field(default="translation_files")
    """Error source, must be translation_files."""

    type: Literal[
        EncryptedPassportElementType.PASSPORT,
        EncryptedPassportElementType.DRIVER_LICENSE,
        EncryptedPassportElementType.IDENTITY_CARD,
        EncryptedPassportElementType.INTERNAL_PASSPORT,
        EncryptedPassportElementType.UTILITY_BILL,
        EncryptedPassportElementType.BANK_STATEMENT,
        EncryptedPassportElementType.RENTAL_AGREEMENT,
        EncryptedPassportElementType.PASSPORT_REGISTRATION,
        EncryptedPassportElementType.TEMPORARY_REGISTRATION,
    ] = field(default=EncryptedPassportElementType.PASSPORT)
    """Type of element of the user's Telegram Passport which has the issue, one
    of `passport`, `driver_license`, `identity_card`, `internal_passport`,
    `utility_bill`, `bank_statement`, `rental_agreement`, `passport_registration`,
    `temporary_registration`."""


class PassportElementErrorUnspecified(PassportElementError, kw_only=True):
    """Object `PassportElementErrorUnspecified`, see the [documentation](https://core.telegram.org/bots/api#passportelementerrorunspecified).

    Represents an issue in an unspecified place. The error is considered resolved when new data is added.
    """

    type: EncryptedPassportElementType = field()
    """Type of element of the user's Telegram Passport which has the issue."""

    element_hash: str = field()
    """Base64-encoded element hash."""

    message: str = field()
    """Error message."""

    source: Literal["unspecified"] = field(default="unspecified")
    """Error source, must be unspecified."""


class Game(Model, kw_only=True):
    """Object `Game`, see the [documentation](https://core.telegram.org/bots/api#game).

    This object represents a game. Use BotFather to create and edit games, their short names will act as unique identifiers.
    """

    title: str = field()
    """Title of the game."""

    description: str = field()
    """Description of the game."""

    photo: list[PhotoSize] = field()
    """Photo that will be displayed in the game message in chats."""

    text: Option[str] = field(default=..., converter=From[str | None])
    """Optional. Brief description of the game or high scores included in the game
    message. Can be automatically edited to include current high scores for
    the game when the bot calls setGameScore, or manually edited using editMessageText.
    0-4096 characters."""

    text_entities: Option[list[MessageEntity]] = field(default=..., converter=From[list["MessageEntity"] | None])
    """Optional. Special entities that appear in text, such as usernames, URLs,
    bot commands, etc."""

    animation: Option[Animation] = field(default=..., converter=From["Animation | None"])
    """Optional. Animation that will be displayed in the game message in chats.
    Upload via BotFather."""


class CallbackGame(Model, kw_only=True):
    """Object `CallbackGame`, see the [documentation](https://core.telegram.org/bots/api#callbackgame).

    A placeholder, currently holds no information. Use BotFather to set up your game.
    """


class GameHighScore(Model, kw_only=True):
    """Object `GameHighScore`, see the [documentation](https://core.telegram.org/bots/api#gamehighscore).

    This object represents one row of the high scores table for a game.
    """

    position: int = field()
    """Position in high score table for the game."""

    user: User = field()
    """User."""

    score: int = field()
    """Score."""


class TypeAliases:
    type RichTexts = typing.Annotated[list[RichText], list]
    type RichText = Sum[
        str,
        RichTextBold,
        RichTextItalic,
        RichTextUnderline,
        RichTextStrikethrough,
        RichTextSpoiler,
        RichTextDateTime,
        RichTextTextMention,
        RichTextSubscript,
        RichTextSuperscript,
        RichTextMarked,
        RichTextCode,
        RichTextCustomEmoji,
        RichTextMathematicalExpression,
        RichTextUrl,
        RichTextEmailAddress,
        RichTextPhoneNumber,
        RichTextBankCardNumber,
        RichTextMention,
        RichTextHashtag,
        RichTextCashtag,
        RichTextBotCommand,
        RichTextButton,
        RichTextAnchor,
        RichTextAnchorLink,
        RichTextReference,
        RichTextReferenceLink,
        RichTexts,
    ]
    type RichBlock = Sum[
        RichBlockParagraph,
        RichBlockSectionHeading,
        RichBlockPreformatted,
        RichBlockFooter,
        RichBlockDivider,
        RichBlockMathematicalExpression,
        RichBlockAnchor,
        RichBlockList,
        RichBlockBlockQuotation,
        RichBlockExpandableBlockQuotation,
        RichBlockPullQuotation,
        RichBlockCollage,
        RichBlockSlideshow,
        RichBlockTable,
        RichBlockDetails,
        RichBlockMap,
        RichBlockButtons,
        RichBlockAnimation,
        RichBlockAudio,
        RichBlockDocument,
        RichBlockPhoto,
        RichBlockVideo,
        RichBlockVoiceNote,
        RichBlockThinking,
    ]
    type InputRichBlock = Sum[
        InputRichBlockParagraph,
        InputRichBlockSectionHeading,
        InputRichBlockPreformatted,
        InputRichBlockFooter,
        InputRichBlockDivider,
        InputRichBlockMathematicalExpression,
        InputRichBlockAnchor,
        InputRichBlockList,
        InputRichBlockBlockQuotation,
        InputRichBlockExpandableBlockQuotation,
        InputRichBlockPullQuotation,
        InputRichBlockCollage,
        InputRichBlockSlideshow,
        InputRichBlockTable,
        InputRichBlockDetails,
        InputRichBlockMap,
        InputRichBlockButtons,
        InputRichBlockAnimation,
        InputRichBlockAudio,
        InputRichBlockDocument,
        InputRichBlockPhoto,
        InputRichBlockVideo,
        InputRichBlockVoiceNote,
        InputRichBlockThinking,
    ]
    type InputFileSource = Sum[str, InputFile]
    type InlineInputMessageContent = Sum[
        InputTextMessageContent,
        InputRichMessageContent,
        InputLocationMessageContent,
        InputVenueMessageContent,
        InputContactMessageContent,
        InputInvoiceMessageContent,
    ]
    type AccessibleMessage = Sum[Message, InaccessibleMessage]
    type ChatId = Sum[int, str]
    type BackgroundFill = Sum[
        BackgroundFillSolid,
        BackgroundFillGradient,
        BackgroundFillFreeformGradient,
    ]
    type ChatMember = Sum[
        ChatMemberOwner,
        ChatMemberAdministrator,
        ChatMemberMember,
        ChatMemberRestricted,
        ChatMemberLeft,
        ChatMemberBanned,
    ]
    type Reaction = Sum[
        ReactionTypeEmoji,
        ReactionTypeCustomEmoji,
        ReactionTypePaid,
    ]
    type ChatBoostSource = Sum[
        ChatBoostSourcePremium,
        ChatBoostSourceGiftCode,
        ChatBoostSourceGiveaway,
    ]
    type TransactionPartner = Sum[
        TransactionPartnerUser,
        TransactionPartnerChat,
        TransactionPartnerAffiliateProgram,
        TransactionPartnerFragment,
        TransactionPartnerTelegramAds,
        TransactionPartnerTelegramApi,
        TransactionPartnerOther,
    ]


__all__ = (
    "AcceptedGiftTypes",
    "AffiliateInfo",
    "Animation",
    "AreaPosition",
    "Audio",
    "BackgroundFill",
    "BackgroundFillFreeformGradient",
    "BackgroundFillGradient",
    "BackgroundFillSolid",
    "BackgroundType",
    "BackgroundTypeChatTheme",
    "BackgroundTypeFill",
    "BackgroundTypePattern",
    "BackgroundTypeWallpaper",
    "Birthdate",
    "BotAccessSettings",
    "BotCommand",
    "BotCommandScope",
    "BotCommandScopeAllChatAdministrators",
    "BotCommandScopeAllGroupChats",
    "BotCommandScopeAllPrivateChats",
    "BotCommandScopeChat",
    "BotCommandScopeChatAdministrators",
    "BotCommandScopeChatMember",
    "BotCommandScopeDefault",
    "BotDescription",
    "BotFullInfo",
    "BotName",
    "BotShortDescription",
    "BotSubscriptionUpdated",
    "BusinessBotRights",
    "BusinessConnection",
    "BusinessIntro",
    "BusinessLocation",
    "BusinessMessagesDeleted",
    "BusinessOpeningHours",
    "BusinessOpeningHoursInterval",
    "CallbackGame",
    "CallbackQuery",
    "Chat",
    "ChatAdministratorRights",
    "ChatBackground",
    "ChatBoost",
    "ChatBoostAdded",
    "ChatBoostRemoved",
    "ChatBoostSource",
    "ChatBoostSourceGiftCode",
    "ChatBoostSourceGiveaway",
    "ChatBoostSourcePremium",
    "ChatBoostUpdated",
    "ChatFullInfo",
    "ChatInviteLink",
    "ChatJoinRequest",
    "ChatLocation",
    "ChatMember",
    "ChatMemberAdministrator",
    "ChatMemberBanned",
    "ChatMemberLeft",
    "ChatMemberMember",
    "ChatMemberOwner",
    "ChatMemberRestricted",
    "ChatMemberUpdated",
    "ChatOwnerChanged",
    "ChatOwnerLeft",
    "ChatPermissions",
    "ChatPhoto",
    "ChatShareTheme",
    "ChatShareThemeBackdrop",
    "ChatShareThemeBackdrops",
    "ChatShareThemeEmoji",
    "ChatShareThemeUniqueGift",
    "ChatShared",
    "Checklist",
    "ChecklistTask",
    "ChecklistTasksAdded",
    "ChecklistTasksDone",
    "ChosenInlineResult",
    "Community",
    "CommunityChatAdded",
    "CommunityChatJoined",
    "CommunityChatRemoved",
    "Contact",
    "CopyTextButton",
    "DateTimeFormatSeq",
    "Dice",
    "DirectMessagePriceChanged",
    "DirectMessagesTopic",
    "DisabledButton",
    "Document",
    "EmojiType",
    "EmojiTypeCustomEmoji",
    "EmojiTypeEmoji",
    "EncryptedCredentials",
    "EncryptedPassportElement",
    "EphemeralMessageParameters",
    "ExternalReplyInfo",
    "File",
    "ForceReply",
    "ForumTopic",
    "ForumTopicClosed",
    "ForumTopicCreated",
    "ForumTopicEdited",
    "ForumTopicReopened",
    "Game",
    "GameHighScore",
    "GeneralForumTopicHidden",
    "GeneralForumTopicUnhidden",
    "Gift",
    "GiftBackground",
    "GiftInfo",
    "Gifts",
    "Giveaway",
    "GiveawayCompleted",
    "GiveawayCreated",
    "GiveawayWinners",
    "InaccessibleMessage",
    "InlineKeyboardButton",
    "InlineKeyboardMarkup",
    "InlineQuery",
    "InlineQueryResult",
    "InlineQueryResultArticle",
    "InlineQueryResultAudio",
    "InlineQueryResultCachedAudio",
    "InlineQueryResultCachedDocument",
    "InlineQueryResultCachedGif",
    "InlineQueryResultCachedMpeg4Gif",
    "InlineQueryResultCachedPhoto",
    "InlineQueryResultCachedSticker",
    "InlineQueryResultCachedVideo",
    "InlineQueryResultCachedVoice",
    "InlineQueryResultContact",
    "InlineQueryResultDocument",
    "InlineQueryResultGame",
    "InlineQueryResultGif",
    "InlineQueryResultLocation",
    "InlineQueryResultMpeg4Gif",
    "InlineQueryResultPhoto",
    "InlineQueryResultVenue",
    "InlineQueryResultVideo",
    "InlineQueryResultVoice",
    "InlineQueryResultsButton",
    "InputChecklist",
    "InputChecklistTask",
    "InputContactMessageContent",
    "InputFile",
    "InputInvoiceMessageContent",
    "InputLocationMessageContent",
    "InputMedia",
    "InputMediaAnimation",
    "InputMediaAudio",
    "InputMediaDocument",
    "InputMediaLink",
    "InputMediaLivePhoto",
    "InputMediaLocation",
    "InputMediaPhoto",
    "InputMediaSticker",
    "InputMediaVenue",
    "InputMediaVideo",
    "InputMediaVoiceNote",
    "InputMessageContent",
    "InputPaidMedia",
    "InputPaidMediaLivePhoto",
    "InputPaidMediaPhoto",
    "InputPaidMediaVideo",
    "InputPollMedia",
    "InputPollOption",
    "InputPollOptionMedia",
    "InputProfilePhoto",
    "InputProfilePhotoAnimated",
    "InputProfilePhotoStatic",
    "InputRichBlock",
    "InputRichBlockAnchor",
    "InputRichBlockAnimation",
    "InputRichBlockAudio",
    "InputRichBlockBlockQuotation",
    "InputRichBlockButtons",
    "InputRichBlockCollage",
    "InputRichBlockDetails",
    "InputRichBlockDivider",
    "InputRichBlockDocument",
    "InputRichBlockExpandableBlockQuotation",
    "InputRichBlockFooter",
    "InputRichBlockList",
    "InputRichBlockListItem",
    "InputRichBlockMap",
    "InputRichBlockMathematicalExpression",
    "InputRichBlockParagraph",
    "InputRichBlockPhoto",
    "InputRichBlockPreformatted",
    "InputRichBlockPullQuotation",
    "InputRichBlockSectionHeading",
    "InputRichBlockSlideshow",
    "InputRichBlockTable",
    "InputRichBlockThinking",
    "InputRichBlockVideo",
    "InputRichBlockVoiceNote",
    "InputRichMessage",
    "InputRichMessageContent",
    "InputRichMessageMedia",
    "InputSharedWidgetMessageContent",
    "InputSticker",
    "InputStoryContent",
    "InputStoryContentPhoto",
    "InputStoryContentVideo",
    "InputTextMessageContent",
    "InputVenueMessageContent",
    "InputWidgetMessageContent",
    "Invoice",
    "KeyboardButton",
    "KeyboardButtonPollType",
    "KeyboardButtonRequestChat",
    "KeyboardButtonRequestManagedBot",
    "KeyboardButtonRequestUsers",
    "LabeledPrice",
    "Link",
    "LinkPreviewOptions",
    "LivePhoto",
    "Location",
    "LocationAddress",
    "LoginUrl",
    "ManagedBotCreated",
    "ManagedBotUpdated",
    "MaskPosition",
    "MaybeInaccessibleMessage",
    "MenuButton",
    "MenuButtonCommands",
    "MenuButtonDefault",
    "MenuButtonWebApp",
    "Message",
    "MessageAutoDeleteTimerChanged",
    "MessageEntity",
    "MessageGenerationStopped",
    "MessageId",
    "MessageOrigin",
    "MessageOriginChannel",
    "MessageOriginChat",
    "MessageOriginHiddenUser",
    "MessageOriginUser",
    "MessageReactionCountUpdated",
    "MessageReactionUpdated",
    "Model",
    "OrderInfo",
    "OwnedGift",
    "OwnedGiftRegular",
    "OwnedGiftUnique",
    "OwnedGifts",
    "PaidMedia",
    "PaidMediaInfo",
    "PaidMediaLivePhoto",
    "PaidMediaPhoto",
    "PaidMediaPreview",
    "PaidMediaPurchased",
    "PaidMediaVideo",
    "PaidMessagePriceChanged",
    "PaidMessagesWaived",
    "PassportData",
    "PassportElementError",
    "PassportElementErrorDataField",
    "PassportElementErrorFile",
    "PassportElementErrorFiles",
    "PassportElementErrorFrontSide",
    "PassportElementErrorReverseSide",
    "PassportElementErrorSelfie",
    "PassportElementErrorTranslationFile",
    "PassportElementErrorTranslationFiles",
    "PassportElementErrorUnspecified",
    "PassportFile",
    "PhotoSize",
    "Poll",
    "PollAnswer",
    "PollMedia",
    "PollOption",
    "PollOptionAdded",
    "PollOptionDeleted",
    "PreCheckoutQuery",
    "PreparedInlineMessage",
    "PreparedKeyboardButton",
    "ProximityAlertTriggered",
    "ReactionCount",
    "ReactionType",
    "ReactionTypeCustomEmoji",
    "ReactionTypeEmoji",
    "ReactionTypePaid",
    "RefundedPayment",
    "ReplyKeyboardMarkup",
    "ReplyKeyboardRemove",
    "ReplyParameters",
    "ResponseParameters",
    "RevenueWithdrawalState",
    "RevenueWithdrawalStateFailed",
    "RevenueWithdrawalStatePending",
    "RevenueWithdrawalStateSucceeded",
    "RichBlock",
    "RichBlockAnchor",
    "RichBlockAnimation",
    "RichBlockAudio",
    "RichBlockBlockQuotation",
    "RichBlockButtons",
    "RichBlockCaption",
    "RichBlockCollage",
    "RichBlockDetails",
    "RichBlockDivider",
    "RichBlockDocument",
    "RichBlockExpandableBlockQuotation",
    "RichBlockFooter",
    "RichBlockList",
    "RichBlockListItem",
    "RichBlockMap",
    "RichBlockMathematicalExpression",
    "RichBlockParagraph",
    "RichBlockPhoto",
    "RichBlockPreformatted",
    "RichBlockPullQuotation",
    "RichBlockSectionHeading",
    "RichBlockSlideshow",
    "RichBlockTable",
    "RichBlockTableCell",
    "RichBlockThinking",
    "RichBlockVideo",
    "RichBlockVoiceNote",
    "RichMessage",
    "RichMessageButton",
    "RichText",
    "RichTextAnchor",
    "RichTextAnchorLink",
    "RichTextBankCardNumber",
    "RichTextBold",
    "RichTextBotCommand",
    "RichTextButton",
    "RichTextCashtag",
    "RichTextCode",
    "RichTextCustomEmoji",
    "RichTextDateTime",
    "RichTextEmailAddress",
    "RichTextHashtag",
    "RichTextItalic",
    "RichTextMarked",
    "RichTextMathematicalExpression",
    "RichTextMention",
    "RichTextPhoneNumber",
    "RichTextReference",
    "RichTextReferenceLink",
    "RichTextSpoiler",
    "RichTextStrikethrough",
    "RichTextSubscript",
    "RichTextSuperscript",
    "RichTextTextMention",
    "RichTextTonAddress",
    "RichTextUnderline",
    "RichTextUrl",
    "SentGuestMessage",
    "SentWebAppMessage",
    "SharedUser",
    "SharedWidgetQuery",
    "ShippingAddress",
    "ShippingOption",
    "ShippingQuery",
    "StarAmount",
    "StarTransaction",
    "StarTransactions",
    "Sticker",
    "StickerSet",
    "Story",
    "StoryArea",
    "StoryAreaType",
    "StoryAreaTypeLink",
    "StoryAreaTypeLocation",
    "StoryAreaTypeSuggestedReaction",
    "StoryAreaTypeUniqueGift",
    "StoryAreaTypeWeather",
    "SuccessfulPayment",
    "SuggestedPostApprovalFailed",
    "SuggestedPostApproved",
    "SuggestedPostDeclined",
    "SuggestedPostInfo",
    "SuggestedPostPaid",
    "SuggestedPostParameters",
    "SuggestedPostPrice",
    "SuggestedPostRefunded",
    "SwitchInlineQueryChosenChat",
    "TextQuote",
    "TonNft",
    "TonNftAttribute",
    "TonWalletCard",
    "TonWalletCardSticker",
    "TonWalletTransfer",
    "TransactionPartner",
    "TransactionPartnerAffiliateProgram",
    "TransactionPartnerChat",
    "TransactionPartnerFragment",
    "TransactionPartnerOther",
    "TransactionPartnerTelegramAds",
    "TransactionPartnerTelegramApi",
    "TransactionPartnerUser",
    "UniqueGift",
    "UniqueGiftBackdrop",
    "UniqueGiftBackdropColors",
    "UniqueGiftColors",
    "UniqueGiftInfo",
    "UniqueGiftModel",
    "UniqueGiftSymbol",
    "Update",
    "User",
    "UserChatBoosts",
    "UserProfileAudios",
    "UserProfilePhotos",
    "UserRating",
    "UsersShared",
    "Venue",
    "Video",
    "VideoChatEnded",
    "VideoChatParticipantsInvited",
    "VideoChatScheduled",
    "VideoChatStarted",
    "VideoNote",
    "VideoQuality",
    "Voice",
    "WebAppData",
    "WebAppInfo",
    "WebhookInfo",
    "Widget",
    "WidgetQuery",
    "WidgetQueryType",
    "WidgetQueryTypeData",
    "WidgetQueryTypeSentTransaction",
    "WidgetQueryTypeSignData",
    "WidgetQueryWallet",
    "WriteAccessAllowed",
)
