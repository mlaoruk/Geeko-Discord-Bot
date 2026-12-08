# Geeko — Multi-Purpose Discord Bot (2019–2021 Archive)

![Status](https://img.shields.io/badge/Status-Archived%20(Legacy)-orange)
![Python](https://img.shields.io/badge/Python-3.8-3776AB?logo=python&logoColor=white)
![Framework](https://img.shields.io/badge/discord.py-v1.x-5865F2?logo=discord&logoColor=white)
![Async](https://img.shields.io/badge/Concurrency-asyncio%20%2B%20aiohttp-2ECC71)
![Hosting](https://img.shields.io/badge/Uptime-Flask%20Keep--Alive-000000?logo=flask&logoColor=white)
![Scale](https://img.shields.io/badge/Peak%20Reach-1%2C000%2B%20Users-blueviolet)
![Commands](https://img.shields.io/badge/Commands-100%2B-informational)

> **Archive Notice:** This repository preserves a legacy software project built between **2020 and 2021**, completely self-taught from documentation and Stack Overflow prior to modern AI coding assistants. It is preserved as an engineering time capsule and is no longer runnable out-of-the-box due to the August 2021 discontinuation of `discord.py` v1.x and Discord's migration to Slash Commands and privileged Message Content Intents.

---

## Project Overview

**Geeko** is an asynchronous, event-driven community automation bot written from scratch in Python. Started as a self-taught passion project during the 2020 lockdowns, the codebase evolved across multiple iterations (spanning **3,500+ lines written across development cycles**, with ~1500 lines preserved in this core snapshot) and scaled to serve **1,000+ active Discord users** with **24/7 cloud uptime**.

Operating Geeko as a live community product meant wearing every hat solo—implementing **100+ active commands and 15+ archived prototypes**, integrating external REST APIs, streaming live audio over Discord voice channels, enforcing per-user rate limits under active server load, triaging bug reports, and iterating directly on community feedback.

---

## System Architecture

```text
                      ┌─────────────────────────────────────────┐
                      │         External Uptime Monitor         │
                      │           (Periodic HTTP GET)           │
                      └────────────────────┬────────────────────┘
                                           │ Port 8080
                                           ▼
┌───────────────────────────────────────────────────────────────────────────────────┐
│                         Cloud Runtime (Replit / Heroku)                           │
│                                                                                   │
│  ┌──────────────────────────────┐        ┌─────────────────────────────────────┐  │
│  │       keep_alive.py          │        │              main.py                │  │
│  │   Flask Server (0.0.0.0)     │        │     discord.py Async Event Loop     │  │
│  │      Background Thread       │        │                                     │  │
│  └──────────────────────────────┘        │  • 98 Active + 15+ Prototyped Cmds  │  │
│                                          │  • RBAC Guards & Cooldown Buckets   │  │
│                                          │  • Stateful bot.wait_for() Games    │  │
│                                          │  • In-Memory Caches (Snipe/AFK)     │  │
│                                          └────┬────────────┬──────────────┬────┘  │
│                                               │            │              │       │
└───────────────────────────────────────────────┼────────────┼──────────────┼───────┘
                                                │            │              │
                     ┌──────────────────────────┘            │              └─────────────────────────┐
                     ▼                                       ▼                                        ▼
         ┌───────────────────────┐              ┌─────────────────────────┐              ┌─────────────────────────┐
         │   External REST APIs  │              │  Voice & Media Pipeline │              │    Local Persistence    │
         │  • Reddit JSON API    │              │  • youtube_dl Extractor │              │  • amounts.json         │
         │  • Dictionary API     │              │  • FFmpeg Audio Transc. │              │  • prefixes.json        │
         │  • Some Random API    │              │  • Discord VoiceClient  │              │    (Prototyped)         │
         │    (Lyrics / Binary)  │              │    (192kbps MP3 Stream) │              │  • In-Memory Channel    │
         │  • Type.fit Quotes    │              │                         │              │    Dicts (Snipe)        │
         └───────────────────────┘              └─────────────────────────┘              └─────────────────────────┘
```

---

## Core Feature Breakdown

### 1. Server Moderation, RBAC & Auto-Moderation
- **Access-Controlled Admin Suite:** Enforces Discord guild and channel permissions via `@commands.has_permissions`, `@commands.has_guild_permissions`, and `@commands.has_role` across `$ban`, `$unban`, `$kick`, `$warn`, `$mute`, `$unmute`, `$addrole` (`$ar`), and `$removerole` (`$rr`). Includes self-targeting guards, automated DM notices to moderated users, and centralized warning embed logs.
- **Channel & Prefix Management:** Supports bulk message purging (`$delete`/`$clear` with integer limits, `all`, and `max`), configurable channel slowmodes up to 6 hours / 21,600 seconds (`$slowmode`, `$slowmodeoff`), `@everyone` permission-overwrite channel locks (`$lock`, `$unlock`), and administrator-gated runtime prefix updates (`$setprefix`/`$cp`).
- **Reaction-Driven Auto-Moderation:** Uses Discord's raw gateway listener (`on_raw_reaction_add`) to track `👎` vote counts on any message in a configured channel (`$setthumbsdown`)—even messages outside the local memory cache—and automatically deletes messages exceeding 4 community downvotes.
- **Experimental Prototypes (Preserved in Source):** Custom word-filter middleware (`$addfilter` + `on_message` scanner), invite-tracking welcome cards (`on_member_join`), automated mute-role creation and hierarchy positioning (`$createmute`, `$movemute`, `$muten`), per-guild JSON prefix persistence (`on_guild_join`/`on_guild_remove`), and a support ticket router (`$createticket`/`$ct`).

### 2. Third-Party REST API Integrations
- **Reddit Meme Engine (`$meme` / `$memes`):** Executes non-blocking HTTP GET requests via `aiohttp.ClientSession` against `r/memes/random/.json`, extracting post titles, permalinks, media URLs, upvotes, downvotes, and comment counts into formatted embeds.
- **Dictionary & Reference Lookups (`$define` / `$dict`):** Queries `api.dictionaryapi.dev` asynchronously via `aiohttp` to parse nested JSON entries for definitions, example sentences, and synonyms with graceful `KeyError` fallbacks.
- **Lyrics, Encoding, Quotes & Search:** Integrates external endpoints for song lyrics with `mystbin` paste overflow handling when responses exceed Discord's 1,024-character embed field limit (`$lyrics`), text-to-binary encoding with live message-edit transitions (`$binary`), randomized inspirational quotes from the 1,500-entry `type.fit` dataset (`$quote`), and dynamic Google query URL builders (`$search`).

### 3. Voice Channel & Audio Streaming Pipeline
- **YouTube-to-Discord Audio Streaming (`$play`, `$join`, `$leave`):** Connects to the invoking user's active Discord voice channel, invokes `youtube_dl` with `bestaudio/best` and `FFmpegExtractAudio` post-processing (192kbps MP3), handles local file rotation (`song.mp3`) with `PermissionError` conflict protection, and streams PCM audio directly through `discord.FFmpegPCMAudio`.
- **Playback Controls (Prototyped):** Includes paused, resumed, and stopped `VoiceClient` state controllers (`$pause`, `$resume`, `$stop`) preserved in source.

### 4. Stateful Minigames & Interactive Social Commands
- **Multiplayer DM Rock-Paper-Scissors (`$rrps`):** Orchestrates a private 2-player match using `bot.wait_for('message')` where the challenged player confirms participation in-channel (20s timeout), both players submit secret moves via Direct Messages under 30-second turn timers, and the bot publishes outcome resolution back in the server channel.
- **Single-Player Minigames:** Outcome-matrix Rock-Paper-Scissors (`$rps`), an RPG encounter system (`$battle`) featuring 8 randomized mobs, 7 combat narratives, and 10-second quick-time typing prompts (`defend`, `attack`, `charge`, `nooooo`), plus `$highlow`, `$8ball`, `$wheelspin`, and archived prototypes (`$akinator`, `$guess`, `$emoteguess`).
- **Reaction-Gated Social Invitations:** Interactive `$beer` and `$treat` offers requiring target-user emoji confirmation (`🍺` / `🍫`) within 15 seconds via `bot.wait_for('reaction_add')`, with live embed updates on acceptance.
- **Multi-Target & Fun Commands:** Uses `commands.Greedy[discord.Member]` for multi-target social actions (`$slap`, `$punch`, `$kill`), intensity-scaled kaomoji hugs (`$hug`), ASCII art rendering via `pyfiglet` (`$ascii`), built-in roast and fun-fact engines (`$roast`, `$fact`), randomized mood/rating generators (`$geekofeels`, `$simprate`), bot relay utilities (`$say`, `$dm`, `$sendlulw`), and prank/easter-egg commands (`$fakebump`, `$hi`, `$hohoho`).

### 5. Virtual Economy & JSON Persistence
- **JSON-Backed Ledger:** Loads persistent user balances from `amounts.json` on startup and supports write-back serialization via `_save()` and manual snapshots (`$save`).
- **Transfers & Cooldown-Gated Earning:** Provides balance lookups (`$bal`), balance-validated peer-to-peer currency transfers (`$send`), and per-user cooldown-gated earning commands (`$beg`, `$mine`, `$find`, `$hack`, `$invest`, plus an archived `$investmeme` stock-trading prototype).

### 6. Giveaways, Polls, Utilities & Diagnostics
- **Timed Giveaways (`$gstart`, `$reroll`):** Role-gated (`Owners`) giveaway scheduler calculating UTC expiration timestamps, reacting with `🎉`, suspending non-blockingly via `asyncio.sleep()`, filtering out the bot account from entrant lists, selecting a random winner, and supporting post-draw rerolls by channel and message ID.
- **Dynamic Polling Suite:** Five preset multi-option reaction poll templates (`$poll` through `$poll5`) plus five custom-emoji poll builders (`$create_poll` through `$create_poll5`) accepting variable `discord.Emoji` arguments.
- **Server Utilities & Community Tools:** Real-time deleted message recovery (`$snipe` via `on_message_delete`), interactive 2-stage custom embed creator (`$embed`), staff-pinged community suggestion box (`$suggest`), timed AFK status with automatic `[AFK]` nickname tagging and restoration (`$afk`, `$afkoff` backed by a custom `s`/`m`/`h`/`d` duration parser), random option picker (`$choose`), live message counters (`$count`, `$countdown`), math embeds (`$add`, `$subtract`, `$multiply`, `$divide`), WebSocket latency checks (`$ping`), comprehensive 12-field guild diagnostics (`$serverinfo`), member profile cards (`$memberinfo`, `$pfp`), and an **11-command categorized help & info system**.

---

## Complete Command Reference

Default prefix: `$` (configurable at runtime via `$setprefix`).

### Moderation & Server Management

| Command | Aliases | Permissions / Access | Description |
| :--- | :--- | :--- | :--- |
| `$ban` | — | `ban_members` (Guild) | Bans a user with self-ban guard, default reason fallback, and DM notification. |
| `$unban` | — | `ban_members` (Guild) | Unbans a user and sends a DM notice. |
| `$kick` | — | `kick_members` (Guild) | Kicks a user with self-kick guard, default reason fallback, and DM notification. |
| `$warn` | — | `kick_members` (Guild) | Issues a warning and logs target, reason, and moderator to a dedicated warning channel. |
| `$mute` | — | `kick_members` (Guild) | Mutes a member with self-mute guard and DM notification (WIP in snapshot). |
| `$unmute` | — | `kick_members` (Guild) | Unmutes a member with DM notification (WIP in snapshot). |
| `$addrole` | `$ar` | `manage_roles` | Assigns a specified `discord.Role` to a target member. |
| `$removerole` | `$rr` | `manage_roles` | Removes a specified `discord.Role` from a target member. |
| `$delete` | `$clear` | `manage_messages` | Bulk-purges `N` messages (with auto-deleting confirmation) or wipes channel with `all` / `max`. |
| `$slowmode` | `$slowmodeon`, `$slowmodeset`, `$onslowmode` | `manage_channels` | Sets channel slowmode delay up to `21600` seconds (6 hours). |
| `$slowmodeoff` | `$so`, `$removeslowmode`, `$offslowmode` | `manage_channels` | Resets channel slowmode delay to `0`. |
| `$lock` | — | `manage_channels` | Denies `send_messages` for `@everyone` on the current or specified text channel. |
| `$unlock` | — | `manage_channels` | Restores `send_messages` for `@everyone` on the current or specified text channel. |
| `$setprefix` | `$changeprefix`, `$sp`, `$cp` | `administrator` (Guild) | Updates the bot's command prefix at runtime. |
| `$setthumbsdown` | — | Open | Configures the channel ID monitored by `on_raw_reaction_add` for `👎` auto-deletion. |

### Third-Party APIs & Reference Lookups

| Command | Aliases | Cooldown | Description |
| :--- | :--- | :--- | :--- |
| `$meme` | `$memes` | 3s / user | Fetches a random `r/memes` post asynchronously via `aiohttp` with image, link, votes, and comments. |
| `$define` | `$dict`, `$dictionary` | None | Queries `api.dictionaryapi.dev` asynchronously for word definitions, examples, and synonyms. |
| `$lyrics` | — | None | Fetches song lyrics via external API with `mystbin` overflow handling above 1,024 characters. |
| `$binary` | `$bi`, `$biner` | None | Converts text to binary via external API with a live message-edit loading transition. |
| `$quote` | — | None | Pulls a random quote from the 1,500-entry `type.fit` quotes API. |
| `$search` | — | None | Builds and returns a formatted Google search URL from the provided query terms. |

### Voice & Audio Streaming

| Command | Aliases | Cooldown | Description |
| :--- | :--- | :--- | :--- |
| `$play` | — | None | Joins caller's voice channel, extracts 192kbps MP3 via `youtube_dl` + FFmpeg, and streams audio. |
| `$join` | — | None | Connects the bot to the invoking user's active voice channel. |
| `$leave` | — | None | Disconnects the bot from the current voice channel. |

### Minigames & RNG

| Command | Aliases | Cooldown | Description |
| :--- | :--- | :--- | :--- |
| `$rrps` | — | None | 2-player Rock-Paper-Scissors with in-channel confirmation (20s) and secret DM move collection (30s). |
| `$rps` | `$rockpaperscissors` | 10s / user | Single-player Rock-Paper-Scissors (`R`/`P`/`S`) using an outcome lookup matrix. |
| `$battle` | — | 20s / user | RPG mob encounter (8 mobs, 7 narratives) with 10-second quick-time typing prompts. |
| `$highlow` | `$hl` | 10s / user | Higher-or-lower guessing minigame around 50. |
| `$8ball` | `$_8ball` | 10s / user | Classic 20-response Magic 8-Ball embed. |
| `$wheelspin` | `$ws` | None | Randomized slot/wheel-spin prototype. |

### Virtual Economy

| Command | Aliases | Cooldown | Description |
| :--- | :--- | :--- | :--- |
| `$bal` | — | None | Displays the user's current coin balance from `amounts.json`. |
| `$send` | — | 10s / user | Validates balance, transfers coins to another member, and persists via `_save()`. |
| `$beg` | — | 30s / user | Awards 0–199 random coins and writes updated balances to disk. |
| `$mine` | — | 40s / user | Simulates mining for 0–999 random coins. |
| `$find` | — | 20s / user | Runs a randomized 3-outcome scavenging event. |
| `$hack` | — | 20s / user | Runs a randomized corporate-hacking prompt across 3 fictional corporations. |
| `$invest` | — | 20s / user | Lists 6 fictional market stocks available for the economy prototype. |
| `$save` | — | None | Manually triggers `_save()` to serialize in-memory balances to `amounts.json`. |

### Giveaways & Polls

| Command | Aliases | Access / Cooldown | Description |
| :--- | :--- | :--- | :--- |
| `$gstart` | — | Role: `Owners` | Schedules a timed `🎉` reaction giveaway with UTC end timestamp and random winner draw. |
| `$reroll` | — | Open | Fetches a finished giveaway message by channel and ID to draw a new random winner. |
| `$poll` | `$p` | 10s / user | Purges trigger and creates a 2-option reaction poll (`👍`, `👎`). |
| `$poll2` | `$p2` | 10s / user | Purges trigger and creates a 3-option reaction poll (`👍`, `❓`, `👎`). |
| `$poll3` | `$p3` | 10s / user | Purges trigger and creates a 3-option reaction poll (`✔`, `❔`, `❌`). |
| `$poll4` | `$p4` | 10s / user | Purges trigger and creates a 2-option numeric poll (`1️⃣`, `2️⃣`). |
| `$poll5` | `$p5` | 10s / user | Purges trigger and creates a 3-option numeric poll (`1️⃣`, `2️⃣`, `3️⃣`). |
| `$create_poll` – `$create_poll5` | — | None / 10s (`3`–`5`) | Custom-emoji poll builders accepting variable `discord.Emoji` arguments. |

### Social, Fun & Pranks

| Command | Aliases | Cooldown | Description |
| :--- | :--- | :--- | :--- |
| `$beer` | — | 10s / user | Interactive beer invitation with 15s reaction acceptance and live embed edit. |
| `$treat` | — | 10s / user | Interactive `🍫` treat offer with self-treat guard and 15s reaction acceptance. |
| `$slap` | — | 10s / user | Multi-target (`Greedy[discord.Member]`) slap command with optional reason. |
| `$punch` | — | 10s / user | Multi-target (`Greedy[discord.Member]`) punch command with optional reason. |
| `$kill` | — | 10s / user | Multi-target (`Greedy[discord.Member]`) comedic elimination command with optional reason. |
| `$hug` | — | 10s / user | Sends a kaomoji hug to a member scaled across 5 intensity tiers (hidden, guild-only). |
| `$roast` | — | 5s / user | Outputs a randomized roast from 12 built-in prompts. |
| `$fact` | `$funfact` | 10s / user | Outputs a randomized fun fact from 29 built-in entries. |
| `$ascii` | — | 10s / user | Converts input text into ASCII banner art using `pyfiglet`. |
| `$geekofeels` | `$gf` | 3s / user | Generates a randomized bot mood embed across 9 emotional states. |
| `$simprate` | `$sr`, `$Simprate`, `$SIMPRATE` | None | Generates a randomized 0–100% simp-rating embed for self or a mentioned member. |
| `$say` | — | 5s / user | Deletes invoking message and repeats text as the bot. |
| `$dm` | — | 10s / user | Deletes invoking message and sends a Direct Message to a target `discord.User`. |
| `$sendlulw` | `$sl` | 10s / user | Deletes invoking message and DMs a KEKW emote image to a target user. |
| `$fakebump` | — | None | Sends a spoofed DISBOARD server-bump confirmation embed. |
| `$hi` | — | None | Timed multi-edit rickroll prank that resets to `"Hi there"`. |
| `$hohoho` | — | None | Hidden holiday easter egg response. |

### Server Utilities, Diagnostics & Timers

| Command | Aliases | Access / Cooldown | Description |
| :--- | :--- | :--- | :--- |
| `$snipe` | — | Open | Displays the most recently deleted message and author in the current channel. |
| `$embed` | — | 10s / user | Interactive 2-step embed builder prompting for title and description (20s timeout per step). |
| `$suggest` | — | Open | Purges trigger, pings a staff review role, and posts a formatted suggestion embed. |
| `$afk` | `$afkset`, `$setafk` | `embed_links` | Prefixes nickname with `[AFK]` for a parsed duration (`s`/`m`/`h`/`d`) and auto-restores it on expiry. |
| `$afkoff` | `$afkremove`, `$removeafk` | `embed_links` | Manually clears AFK status and resets nickname. |
| `$serverinfo` | `$si` | Open | 12-field guild diagnostic embed (owner, channel counts, categories, creation date, region, verification, ID). |
| `$memberinfo` | `$userinfo`, `$aboutuser`, `$mi` | Open | Profile embed showing ID, account/join timestamps, full role list, top role, bot flag, and avatar. |
| `$pfp` | `$avatar` | Open | Displays a full-size embed of a target member's profile picture. |
| `$ping` | — | 10s / user | Reports Discord WebSocket gateway latency (`bot.latency`). |
| `$choose` | — | Open | Randomly selects one item from 2+ provided options. |
| `$count` | — | Open | Runs a live incrementing counter by editing a single message every second. |
| `$countdown` | — | Open | Live countdown counter prototype from a starting value. |
| `$timeconvert` | — | Open | Utility prototype converting timer strings into minutes. |
| `$react`, `$checkreacts` | — | Open | Reaction-event test stubs (`wait_for_reaction` prototype). |

### Math & Categorized Help System

| Category | Commands & Aliases | Description |
| :--- | :--- | :--- |
| **Math Suite** | `$add` (`$a`), `$subtract` (`$s`), `$multiply` (`$m`), `$divide` (`$d`) | Arithmetic operations on two integers formatted inside clean Discord embeds. |
| **Help Hub** | `$help` | Root categorized navigation menu linking to all help pages. |
| **Help Pages** | `$helptools` (`$helptool`), `$helptools2` (`$helptool2`), `$helpfun`, `$helpfun2`, `$helpmath` (`$helpmaths`), `$helpmusic`, `$helpcurrency`, `$helpminigames` (`$helpminigame`), `$helpmemes` (`$helpmeme`) | Paginated, color-coded command documentation embeds across every bot module. |
| **Bot Metadata** | `$info` | Displays creators, official Discord server invite, Reddit community (`r/GeekoDiscordBot`), and support email. |

### Gateway Events & Archived Prototypes (Preserved in `main.py`)

| Type | Name / Identifier | Implementation Details |
| :--- | :--- | :--- |
| **Active Events** | `on_ready`, `on_message_delete`, `on_raw_reaction_add` | Startup balance loading & `$help` presence status, per-channel deleted message cache, and raw `👎` auto-moderation listener. |
| **Prototyped Moderation** | `$createmute`, `$movemute`, `$muten`, `$addfilter` + `on_message` | Automated `muted` role creation/repositioning and a custom server word-filter scanner. |
| **Prototyped Server Infra** | `on_guild_join`, `on_guild_remove`, `get_prefix`, `on_member_join`, `$createticket` (`$ct`) | Per-guild `prefixes.json` persistence, invite-tracking welcome embeds, and a support ticket router. |
| **Prototyped Music** | `$pause`, `$resume`, `$stop` | `VoiceClient` playback state controllers. |
| **Prototyped Games & Tools** | `$akinator`, `$guess`, `$emoteguess`, `$investmeme` (`$buymeme`), `$reminder` (`$remindme`, `$remind_me`) | Interactive Akinator integration, 1–10 number guessing game, emote quiz, meme-stock trading, and scheduled reminders (5m–90d). |

---

## Technical Concepts & Engineering Patterns

| Concept | Implementation in Codebase |
| :--- | :--- |
| **Asynchronous Concurrency** | Non-blocking `asyncio` coroutines (`async`/`await`) enabling simultaneous API requests, multi-user minigame sessions, AFK timers, and timed giveaways without stalling the main gateway heartbeat. |
| **Multi-Threaded Keep-Alive** | `keep_alive.py` isolates a blocking `Flask` WSGI HTTP server (`0.0.0.0:8080`) on a background `threading.Thread` so free-tier cloud containers (Replit/Heroku) remain online 24/7 alongside Discord's async event loop. |
| **Rate Limiting & Fault Tolerance** | Per-user token-bucket cooldowns (`@commands.cooldown(1, seconds, BucketType.user)`) paired with localized `@<cmd>.error` handlers catching `CommandOnCooldown`, `MissingPermissions`, `BadArgument`, and `asyncio.TimeoutError`. |
| **Type Converters & Greedy Parsing** | Leverages `discord.py` type annotations (`discord.Member`, `discord.User`, `discord.Role`, `discord.TextChannel`, `discord.Emoji`), custom `convert()` duration parsing, and `commands.Greedy[discord.Member]` for multi-target inputs. |
| **Event-Driven State Management** | Combines gateway events (`on_ready`, `on_message_delete`, `on_raw_reaction_add`) with in-memory channel dictionaries (`snipe_message_author`/`content`) and local JSON serialization (`amounts.json`). |

---

## Repository File Breakdown

| File | Role & Implementation Details |
| :--- | :--- |
| **`main.py`** | Monolithic core application (~1,450 lines in this archived snapshot). Initializes Discord Intents, a 21-color embed palette dictionary, gateway event listeners, 98 active commands, 15+ archived prototypes, external REST API consumers, FFmpeg audio streaming, cooldown error handlers, and JSON state persistence. |
| **`keep_alive.py`** | Lightweight multi-threaded `Flask` server exposing an HTTP health-check endpoint (`/`) on port `8080`, invoked prior to `bot.run(TOKEN)` to keep cloud hosting instances continuously online. |
| **`pyproject.toml`** | Poetry dependency manifest pinning the original Python 3.8 runtime and core libraries (`discord`, `aiohttp`, `replit`, `flask`, `youtube-dl`, `pyfiglet`). |
| **`.gitignore`** | Excludes credentials (`.env`), runtime user ledgers (`amounts.json`), downloaded voice audio caches (`*.mp3`), and legacy IDE/Replit configuration artifacts. |

---

## Engineering Retrospective

Building, scaling, and eventually watching a two-year live application break taught me foundational engineering lessons before I ever stepped into a formal computer science class:

1. **Upstream Platform & Dependency Risk:** In August 2021, the lead maintainer of `discord.py` archived the project during Discord's mandatory migration to Slash Commands and privileged intents, breaking v1.x bots across the ecosystem. Experiencing a hard platform sunset firsthand taught me to evaluate dependency health, abstract external APIs behind clean interfaces, and design resilient systems that aren't tightly coupled to a single vendor.
2. **Modular Architecture (Monolith to Cogs):** Packing 100+ commands into a single `main.py` led to duplicated per-command `@error` handlers, a second `on_ready` definition silently shadowing the first `amounts.json` loader, and missing imports like `mystbin` going unnoticed in rarely hit branches. Rebuilding Geeko today would decompose features into domain-specific Cogs (`cogs/moderation.py`, `cogs/music.py`, `cogs/economy.py`, `cogs/games.py`) with a shared global `on_command_error` handler and linting in CI.
3. **Async Consistency & Transactional Storage:** Early commands mixed blocking `requests.get()` calls inside `async def` handlers (`$binary`, `$lyrics`, `$quote`) alongside async `aiohttp` calls (`$meme`, `$define`), and relied on flat-file JSON (`amounts.json`) for currency state. Modernizing this would standardize all network I/O on a single persistent `aiohttp.ClientSession` and replace flat JSON files with async SQLite (`aiosqlite`) or PostgreSQL for concurrency safety.
4. **Cloud Security & Secret Hygiene:** Developing on free-tier public cloud workspaces (Replit) introduced me early to the real-world risks of public source visibility, credential exposure, and access control—cementing strict habits around environment variables (`.env`), secret rotation, and principle-of-least-privilege permissions.

---

## License

This archived project is released under the **MIT License**.
