# EXTINCTION Bot Setup

A separate, administrator-operated Discord management bot for the EXTINCTION server.

## Safety

- Does not send automatic join/welcome messages.
- Does not edit channels, roles, permissions, or server settings on startup.
- Does not replace or interact with your existing bots.
- The only included server-changing command is `/replace_welcome`.
- That command is restricted to server administrators and targets only the configured `#👋welcome` channel in the EXTINCTION server.

## Deploy on Railway

1. Deploy this repository as a Python service.
2. Add the Railway variable `DISCORD_TOKEN` with the bot token from the Discord Developer Portal.
3. Invite the bot to the EXTINCTION server with the `bot` and `applications.commands` scopes.
4. Grant it View Channel, Read Message History, Manage Messages and Send Messages in `#👋welcome` only.
5. Keep the bot offline or remove its channel access whenever you do not need it.

## Command

- `/replace_welcome` — manually removes messages in the configured welcome channel and posts the approved EXTINCTION welcome message. It does nothing unless an administrator runs it.

The bot intentionally has no member-join event handler and performs no destructive action on startup.
