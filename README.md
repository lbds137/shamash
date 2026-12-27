# Shamash

Custom commands for [YAGPDB](https://yagpdb.xyz), a Discord bot, with copy-paste recipes and
an emulator for testing commands on your own computer.

It is for people who run a Discord server with YAGPDB and want more than its built-in
commands, and for people who write YAGPDB commands themselves.

**Author:** Vladlena Costescu (@lbds137)

## Three ways to use it

| You want | What you need | Start at |
|----------|---------------|----------|
| One command for your server | YAGPDB on your server and access to its control panel | [Cookbook](docs/COOKBOOK.md) |
| To test commands without Discord | `git`, `make` and Go 1.26 or newer | [Testing on your computer](#testing-on-your-computer) |
| The whole set of commands | The first row, plus `git`, Python 3 and, in practice, YAGPDB premium | [Setup](docs/SETUP.md) |

### One command

The [cookbook](docs/COOKBOOK.md) has six commands that work on their own: an economy with a
daily claim, a moderation log, a welcome message, reaction roles, XP levels and a
leaderboard. Each file starts with the trigger to choose. Create a custom command in YAGPDB's
control panel, set that trigger, paste in the file, change the settings near its top, and save.

### The whole set

The commands in `commands/` share stored settings and call each other, so they take more work
to install than a recipe: you create each one in YAGPDB, then tell the set which number
YAGPDB gave it. [Setup](docs/SETUP.md) gives the order.

On a free (non-premium) server part of the set does not work: three commands are too long to
save, first-time setup stops part way, and YAGPDB allows 10 slash commands where this set has
16. See [free server limits](docs/SETUP.md#free-server-limits).

## Commands

Each file's header, at its top, gives its trigger, its panel group and, for slash commands,
its options. **Staff** marks the `Staff Utility` group. Staff commands that act on the server also
check the caller themselves (the Staff role, or Administrator); restrict the group to your staff
roles anyway, as a second layer.

Text commands use your server's YAGPDB prefix, written `-` below.

### Rules and editing

| File | What it does |
|------|--------------|
| `rule_slash.gohtml` | `/rule`: show one rule by number, or browse them all |
| `rules_pager.gohtml` | The buttons and menu of the `/rule` browse view |
| `rules.gohtml` | **Staff.** `-rules`: post the server rules, all or a range |
| `edit_slash.gohtml` | **Staff.** `/edit`: edit a rule or a stored entry in a form, or delete one after a confirmation. The Roles, Staff and Commands sections take Administrator |
| `edit_modal.gohtml` | **Staff.** Saves what the `/edit` form submits |
| `edit_confirm.gohtml` | **Staff.** The confirmation buttons of the `/edit` deletes |
| `edit_pick.gohtml` | **Staff.** The menu shown by `/edit entry` with no options |

### Members and staff

| File | What it does |
|------|--------------|
| `staff_slash.gohtml` | **Staff.** `/staff`: one slash command for the staff tools (roles, inactivity, channel activity, rules, bump reset, reputation, first-time setup) |
| `staff_roles.gohtml` | **Staff.** Choose which roles a hiatus removes |
| `staff_roles_pick.gohtml` | **Staff.** The role menu of `staff_roles` |
| `hiatus_slash.gohtml` | **Staff.** `/hiatus`: step away from staff duties; removes your staff roles and records them |
| `unhiatus_slash.gohtml` | `/unhiatus`: get the recorded staff roles back. In the everyone group, because a person on hiatus may no longer have a staff role |
| `inactivity.gohtml` | **Staff.** `-inactivity`: post the opening, reminder and closing announcements of an inactivity prune, set its date, or review a member |
| `inactivity_prune_pick.gohtml` | **Staff.** The member menu and kick confirmation of a prune |
| `role_ping_slash.gohtml` | **Staff.** `/role_ping`: ping any role, with an optional message |
| `batch_delrep.gohtml` | **Staff.** Remove up to 5 members from YAGPDB's reputation leaderboard at once |

### Channels and messages

| File | What it does |
|------|--------------|
| `channel_tracker.gohtml` | Records when each channel was last used (runs on every message, says nothing) |
| `channel_activity.gohtml` | **Staff.** Which channels have gone quiet, from what the tracker recorded |
| `channel_activity_pager.gohtml` | **Staff.** The pages, buttons and CSV download of that report |
| `directory.gohtml` | **Staff.** Every week, clears YAGPDB's messages in its channel and posts a list of the server's channels and their topics |
| `channel_link.gohtml` | A message that is only a channel mention posts linked notes in both channels, to move a conversation. The member must be able to see and post in the other channel |
| `pointer_slash.gohtml` | `/pointer`: post a link to a message, with an optional note |
| `message_pointer.gohtml` | The text version of `/pointer` |

### Hebrew, gematria, ciphers and colors

| File | What it does |
|------|--------------|
| `gematria_slash.gohtml` | `/gematria`: the gematria of Hebrew text |
| `gematria.gohtml` | Calculates and draws the result for `/gematria` and the Hebrew commands, with tarot associations |
| `gematria_bootstrap.gohtml` | **Staff.** Run once to store the tables the gematria commands read |
| `hebrew_slash.gohtml` | `/hebrew`: atbash cipher, Paleo-Hebrew and Arabic to Hebrew, word pyramids, random letters |
| `atbash.gohtml` | Text version of `/hebrew atbash` |
| `alefbet.gohtml` | Text version of `/hebrew alefbet` |
| `pyramid.gohtml` | Text version of `/hebrew pyramid` |
| `rand_hebrew.gohtml` | Text version of `/hebrew random` |
| `cipher_slash.gohtml` | `/cipher`: Vigenère encode, decode and crack, and decoding for two 2009 toy ciphers. None of it is secure |
| `cipher_old.gohtml` | Helper that `/cipher oldcipher` calls |
| `color_slash.gohtml` | `/color`: contrast of one color or up to 10, a random color, a hex code as a number |
| `contrast.gohtml` | Text command for a color's contrast against dark and light |
| `rand_color.gohtml` | Text command for a random color |
| `hex_to_int.gohtml` | A message that is only a `#RRGGBB` code is answered with its integer value |

### Stored settings

| File | What it does |
|------|--------------|
| `db_slash.gohtml` | `/db`: view, browse, set, add, remove, delete and export stored entries. Replies are private; members reach their own entries, staff also the server's and other members'. Changing the server's Roles, Staff and Commands sections takes Administrator |
| `db_get_embed.gohtml` | Show a stored value in an embed |
| `db_get_text.gohtml` | Show a stored value as plain text. The reply names who asked and pings nobody |
| `simple_db_lookup.gohtml` | **Staff.** Look up a server entry by section and name |

### General and knowledge

| File | What it does |
|------|--------------|
| `avatar_viewer.gohtml` | Show the avatar of yourself, a user ID, or the person in a linked message or moderation log entry |
| `avatar_menu.gohtml` | A member's avatar from their right-click menu (Apps, then View Avatar) |
| `hugemoji.gohtml` | Show custom emoji large |
| `emoji_menu.gohtml` | The same from a message's right-click menu (Apps, then Expand Emoji) |
| `dismiss.gohtml` | The Dismiss button under the two right-click commands' posts |
| `prompt.gohtml` | **Staff.** `/prompt`: write a prompt in a form and post it to a channel or forum |
| `prompt_post.gohtml` | **Staff.** Posts what the `/prompt` form submits |
| `timestamp_slash.gohtml` | `/timestamp`: when a Discord ID was created, for example `/timestamp id:175928847299117063` |
| `timestamp.gohtml` | Text version of `/timestamp` |
| `define_slash.gohtml` | `/define`: link to a term in the glossary at thenighthouse.org; change the address in the file for your own glossary |

### Bump reminders

For servers that "bump" themselves on a server listing site.

| File | What it does |
|------|--------------|
| `bump_check.gohtml` | A message with 👍 records a bump, if the last one was over 2 hours ago |
| `bump_remind.gohtml` | Every 12 hours, reminds the Bump role (or the server owner) if the last bump is over 2 hours old |
| `bump_reset.gohtml` | **Staff.** Forget the last recorded bump |

### Plumbing

| File | What it does |
|------|--------------|
| `bootstrap.gohtml` | **Staff (Administrator).** First-time setup of the stored settings |
| `setup_slash.gohtml` | **Staff.** `/setup`: choose the roles and channels the commands use |
| `config_sync.gohtml` | **Staff.** Every hour, records each command's YAGPDB number; generated from `deploy/panel.json` |
| `embed_exec.gohtml` | Draws and sends embeds for the other commands |
| `message_link.gohtml` | Expands a message link into an embed that quotes the message. It has no trigger of its own and no command here calls it |
| `ticket_clean.gohtml` | For a ticket channel only: deletes anything that is not a `tickets open [reason]` command and explains the format |

Commands no longer in use are in [`retired/`](retired/README.md).

## Testing on your computer

The emulator in `tools/emulator/` runs YAGPDB command templates without Discord. It uses a
copy of YAGPDB's template engine and applies its limits, so you can find mistakes before you
paste.

```bash
git clone https://github.com/lbds137/shamash.git
cd shamash
make build-emulator
./bin/yagtest run -args daily -verbose docs/cookbook/economy.gohtml
```

It runs your own template files too:

```bash
./bin/yagtest run path/to/command.gohtml                      # run one command
./bin/yagtest run -no-premium -strict path/to/command.gohtml  # fail where a free server would
./bin/yagtest check commands/*/*.gohtml                       # parse only, plus warnings
```

What it models:

- Mock messages, members, roles and a database, plus `execCC` chains and reaction triggers
- YAGPDB's execution limits (database calls, Discord calls, `execCC`, operations, output
  size). A breached limit is a warning; `-strict` makes it a failure
- YAML tests that check output, database, messages and roles, with snapshots

For working on this repository:

```bash
make test          # all template tests, checked against db_schema.yaml
make watch         # rerun them when a command or test changes
make ci            # everything CI runs (also needs Python 3 and Node)
make minify        # write shorter copies of over-10,000-character commands to dist/free/
make test-minified # run the test suite against those copies
```

[`tools/ide/`](tools/ide/) has GoLand snippets, and
[`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) describes how the commands fit together.

## Project layout

```
commands/         the commands, one folder per topic
retired/          commands no longer in use
deploy/           the list of command numbers per server, and deploy tooling
tools/emulator/   the emulator
docs/             setup, cookbook and design notes
scripts/          generators and checks
```

## Contributing

A new command needs the usual header (trigger type, trigger, group, dependencies), tests in
`tools/emulator/testdata/`, a number in `deploy/panel.json` and in
`deploy/panel.example.json`, and a line in the list above. Run `make config-sync` after changing
`panel.json`; `make ci` checks both panel files, the generated `config_sync` and the list.

## AI-assisted development

Development of Shamash is AI-assisted, using several AI models from multiple providers, openly labeled as such. Every change lands by pull request after AI review, the automated test suite and CI; the maintainer decides product and design questions.

## License

This project is released under the same license as YAGPDB (MIT License).
