# Setting up the command set on your own server

This installs the commands in `commands/` on a server you run. For a single stand-alone
command, use the [cookbook](COOKBOOK.md) instead.

These steps come from reading the code and running it in the emulator. They have not been
walked through on a brand-new Discord server, so expect to adjust, and please report what
was wrong.

## What you need

- A Discord server with [YAGPDB](https://yagpdb.xyz) added, and access to its control panel
- YAGPDB premium for the whole set (see [free server limits](#free-server-limits))
- A copy of this repository on your computer (`git clone`), and Python 3

## Before you start

Commands call each other by number. YAGPDB gives every custom command a number, different on
every server. You list your numbers in a file, and the `config_sync` command copies them
into YAGPDB's database once an hour so that commands can find each other.

The `deploy/panel.json` in this repository lists the maintainer's own servers.
**You make your own** (step 4). The committed `config_sync` does nothing on your server.

You do not need every command. Commands that work only together:

| If you add | Also add |
|------------|----------|
| Almost any command that replies | `embed_exec` |
| `gematria_slash`, `hebrew_slash`, `alefbet`, `atbash`, `pyramid`, `rand_hebrew` | `gematria`, `gematria_bootstrap` |
| `rule_slash` | `rules_pager` |
| `edit_slash` | `edit_modal`, `edit_confirm`, `edit_pick` |
| `cipher_slash` | `cipher_old` (for its `oldcipher` option) |
| `rand_color` | `hex_to_int` |
| `simple_db_lookup` | `db_get_embed` |
| `channel_activity` | `channel_activity_pager`, `channel_tracker` |
| `inactivity` | `inactivity_prune_pick`, `db_slash` |
| `staff_roles` | `staff_roles_pick` |
| `staff_slash` | the tools you want in it: `staff_roles`, `inactivity`, `channel_activity`, `rules`, `bump_reset`, `batch_delrep`, `bootstrap` |
| `avatar_menu`, `emoji_menu` | `dismiss` |
| `prompt` | `prompt_post` |

Always add `bootstrap`, `setup_slash` and `config_sync`.

## 1. Make two command groups

In YAGPDB's control panel, create two custom command groups:

- `Utility`: everyone
- `Staff Utility`: restrict it to your staff roles

Do the restriction first, and give yourself the staff role, or the group may shut you out too.
Staff commands that act on the server also check the caller themselves (the Staff role
set with `/setup`, or Administrator), so the group is a second layer: keep both.

## 2. Add the commands

The paths below are under `commands/`. For each file, create a custom command and copy these
from the header at the top of the file:

| Header line | Control panel setting |
|-------------|-----------------------|
| `Trigger type` | Trigger type |
| `Trigger` | Trigger text |
| `Group` | Command group |
| `Interval` | Interval, for hourly commands |
| `Defer mode` | Defer mode, for slash commands, buttons and forms |
| `Slash description` | Description of the slash command |
| `Slash subcommand: name description` | One subcommand |
| `Slash option: name type description` | One option. `!` after the type means required; `sub.name` belongs to subcommand `sub` |

Then paste the whole file as the command's code and save.

Restrict these to channels in the panel:

| Command | Channel setting |
|---------|-----------------|
| `ticket_clean` | **Only your ticket channel.** It deletes every other message where it runs |
| `bump_check` | Only your bump channel, or any 👍 anywhere counts as a bump |
| `bump_remind` | The channel to post the reminder in |
| `directory` | A channel of its own: each run removes YAGPDB's recent messages there |
| `config_sync` | Any channel. An hourly command with no channel never runs |

YAGPDB runs at most 5 message-triggered commands for one message (3 on a free server).
`channel_tracker` runs on every message, so it takes one of those places.

## 3. Note each command's number

The control panel shows a number for every custom command. Write them down next to the file
names.

## 4. List your numbers

Copy [`deploy/panel.example.json`](../deploy/panel.example.json) (its IDs are made up) to your
own file, which git ignores, so that updating does not overwrite it:

```bash
cp deploy/panel.example.json deploy/panel.local.json
```

In `deploy/panel.local.json`:

- set `guild` to your server's ID (in Discord, turn on Developer Mode, right-click the
  server, Copy Server ID)
- set `tier` to `premium` or `free`
- change each command's number to yours, and delete the lines of commands you did not add

Then generate your copy of `config_sync`:

```bash
python3 scripts/gen-config-sync.py --panel deploy/panel.local.json --out config_sync.local.gohtml
```

Paste `config_sync.local.gohtml` into your `config_sync` command, and check that it is enabled
and has a channel. It runs within an hour. Steps 5 and 6 can go ahead before then; step 7 has
to wait for it.

## 5. First-time setup

In the channel you want the helper commands to run in, as an Administrator, type this with
your YAGPDB prefix and your staff role's ID:

```
-bootstrap 123456789012345678
```

It stores default settings, the staff role and that channel.

The stored prefix defaults to `/`. If your YAGPDB prefix is something else, store it, because
some commands (such as `ticket_clean`) read it. Do this while you hold the staff role, or `/db`
writes to your own entries instead of the server's:

```
/db set key:Global:Command Prefix value:-
```

## 6. Choose roles and channels

```
/setup roles
/setup channels
/setup view
```

`/setup roles` sets the staff, member, active, inactive and bump roles. `/setup channels` sets
the helper channel and the moderation log channel.

## 7. Fill in what the features read

| Feature | Do this |
|---------|---------|
| Gematria and Hebrew commands | Run `-gematria_bootstrap` once |
| Rules | `/edit rule rule:1`, and so on for each rule |
| Hiatus | `/staff roles`, to choose the roles a hiatus removes |
| Inactivity prune | `/edit entry` with no options, for the announcement texts; `/staff inactivity_date` for the date |
| Glossary | Change the website address in `define_slash` to your own, or leave that command out |

## Free server limits

YAGPDB gives a server without premium less room, and part of this set does not fit:

- **Command length, 10,000 characters.** For commands over it, paste the copy in `dist/free/`
  where there is one. `db_slash`, `cipher_slash` and `hebrew_slash` are still too long, so
  `/db`, `/cipher` and `/hebrew` cannot be installed.
- **10 database calls per run.** `bootstrap` needs more: it saves the first settings section
  and then stops with an error. Set roles and channels with `/setup` instead (not tried on a
  free server). Other commands may
  reach this limit too; they have not all been checked.
- **10 slash commands.** The set has 16, so choose.
- **One `execCC` per run.** Set the stored `ExecCC Limit` to `1`
  (`/edit entry section:Global name:ExecCC Limit`).
- **3 message-triggered commands per message.**

Without `/db`, change the stored prefix with `/edit entry section:Global name:Command Prefix`.

## Updating

YAGPDB does not read this repository. To update, pull, then paste each changed file into its
command again, except `config_sync`: generate yours again (step 4) when your numbers change or
you add a command.

The other files in `deploy/` and the `deploy-manifest` make target are the maintainer's
browser-based deploy tooling, set up for this repository. You do not need them.
