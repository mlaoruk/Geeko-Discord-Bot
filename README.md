# Geeko — Multi-Purpose Discord Bot (2019–2021 Archive)

![Status](https://img.shields.io/badge/Status-Archived%20(Legacy)-orange)
![Python](https://img.shields.io/badge/Python-3.8-3776AB?logo=python&logoColor=white)
![Framework](https://img.shields.io/badge/discord.py-v1.x-5865F2?logo=discord&logoColor=white)
![Async](https://img.shields.io/badge/Concurrency-asyncio%20%2B%20aiohttp-2ECC71)
![Hosting](https://img.shields.io/badge/Uptime-Flask%20Keep--Alive-000000?logo=flask&logoColor=white)
![Scale](https://img.shields.io/badge/Peak%20Reach-1%2C000%2B%20Users-blueviolet)
![Commands](https://img.shields.io/badge/Commands-100%2B-informational)

> **Archive Notice:** This repository preserves a legacy software project built between **2019 and 2021**, completely self-taught from documentation and Stack Overflow prior to modern AI coding assistants. It is preserved as an engineering time capsule and is no longer runnable out-of-the-box due to the August 2021 discontinuation of `discord.py` v1.x and Discord's migration to Slash Commands and privileged Message Content Intents.

---

## Project Overview

**Geeko** is an asynchronous, event-driven community automation bot written from scratch in Python. Started as a self-taught passion project during the 2020 lockdowns, the codebase evolved across multiple iterations (spanning **3,500+ lines written across development cycles**, with ~1500 lines preserved in this core snapshot) and scaled to serve **1,000+ active Discord users** with **24/7 cloud uptime**.

Operating Geeko as a live community product meant wearing every hat solo—implementing **100+ active and prototyped commands**, integrating external REST APIs, streaming live audio over Discord voice channels, enforcing per-user rate limits under active server load, triaging bug reports, and iterating directly on community feedback.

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
│  │  Daemonized Background Thread│        │                                     │  │
│  └──────────────────────────────┘        │  • 100+ Command & Event Handlers    │  │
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
         │  • Dictionary API     │              │  • FFmpeg Audio Transc. │              │  • Replit DB / JSON     │
         │  • Lyrics / Binary /  │              │  • Discord VoiceClient  │              │    State Serialization  │
         │    Quotes Endpoints   │              │    (192kbps MP3 Stream) │              │                         │
         └───────────────────────┘              └─────────────────────────┘              └─────────────────────────┘
```

---

## Core Feature Breakdown (100+ Commands)

### 1. Server Moderation, RBAC & Auto-Moderation
* **Access-Controlled Admin Suite:** Enforces Discord guild and channel permissions via `@commands.has_permissions`, `@commands.has_guild_permissions`, and `@commands.has_role` across `$ban`, `$unban`, `$kick`, `$warn`, `$mute`, `$unmute`, `$addrole` (`$ar`), and `$removerole` (`$rr`). Includes automated DM notices to moderated users and centralized warning embed logs. * **Channel Management:** Supports bulk message purging (`$delete`/`$clear` with integer limits, `all`, and `max`), configurable channel slowmodes up to 6 hours (`$slowmode`, `$slowmodeoff`), `@everyone` permission-overwrite channel locks (`$lock`, `$unlock`), and runtime prefix updates (`$setprefix`/`$cp`). * **Reaction-Driven Auto-Moderation:** Uses Discord's raw gateway listener (`on_raw_reaction_add`) to track `👎` vote counts on any message—even messages not in memory cache—and automatically deletes messages exceeding the community downvote threshold (`$setthumbsdown`).
* **Experimental Prototypes (Preserved in Source):** Custom word-filter middleware (`on_message`), invite-tracking welcome cards (`on_member_join`), automated mute-role positioning (`$createmute`, `$movemute`, `$muten`), per-guild JSON prefix storage (`on_guild_join`/`on_guild_remove`), and a support ticket router (`$createticket`).

### 2. Third-Party REST API Integrations
* **Reddit Meme Engine (`$meme` / `$memes`):** Executes non-blocking HTTP GET requests via `aiohttp.ClientSession` against `r/memes` JSON feeds, extracting post titles, permalinks, media URLs, upvotes, downvotes, and comment metrics into formatted embeds.
* **Dictionary & Reference Lookups (`$define` / `$dict`):** Queries `api.dictionaryapi.dev` asynchronously to parse nested JSON structures for definitions, example sentences, and synonyms with graceful `KeyError` fallbacks.
* **Lyrics, Encoding & Quotes:** Integrates external endpoints for song lyrics with `mystbin` overflow handling when responses exceed Discord's 1,024-character embed field limit (`$lyrics`), text-to-binary encoding with live message-edit transitions (`$binary`), randomized inspirational quotes from a 1,500-entry API dataset (`$quote`), and dynamic Google query builders (`$search`).

### 3. Voice Channel & Audio Streaming Pipeline
* **YouTube-to-Discord Audio Streaming (`$play`, `$join`, `$leave`):** Connects to the invoking user's active Discord voice channel, invokes `youtube_dl` with `bestaudio/best` and `FFmpegExtractAudio` post-processing (192kbps MP3), manages local file rotation (`song.mp3`) with `PermissionError` conflict handling, and streams PCM audio directly through `discord.FFmpegPCMAudio`. * **Playback Controls (Prototyped):** Includes paused/resumed/stopped `VoiceClient` state controllers (`$pause`, `$resume`, `$stop`).

### 4. Stateful Minigames & Virtual Economy
* **Interactive Event-Loop Games:** Built multi-step, concurrent games using `bot.wait_for('message')` and `bot.wait_for('reaction_add')` with custom predicate checks and `asyncio.TimeoutError` handling:
  * **Multiplayer DM Rock-Paper-Scissors (`$rrps`):** Orchestrates a private 2-player match where both players confirm participation in-channel, submit secret moves via Direct Messages under 30-second turn timers, and receive automated outcome resolution in the public channel. * **Single-Player Minigames:** Outcome-matrix Rock-Paper-Scissors (`$rps`), RPG encounter system (`$battle`) featuring 8 randomized mobs, 7 combat narratives, and 10-second quick-time typing prompts, plus `$highlow`, `$8ball`, `$wheelspin`, and an archived `$akinator` prototype.
  * **Reaction-Gated Social Prompts:** Interactive `$treat` and `$beer` invitations requiring target-user emoji confirmation within 15 seconds, plus multi-target `commands.Greedy[discord.Member]` social commands (`$slap`, `$punch`, `$hug` with intensity scaling, `$roast`, `$fact`, `$ascii` via `pyfiglet`).
* **JSON-Backed Economy System:** Loads persistent user ledgers on startup (`on_ready` -> `amounts.json`) and supports balance queries (`$bal`), balance-validated peer-to-peer transfers (`$send`) with write-back serialization (`_save()`), and cooldown-gated earning commands (`$beg`, `$mine`, `$find`, `$hack`, `$invest`).  ### 5. Giveaways, Polls, Diagnostics & Help System * **Timed Giveaways (`$gstart`, `$reroll`):** Role-gated giveaway scheduler calculating UTC expiration timestamps, reacting with `🎉`, suspending non-blockingly via `asyncio.sleep()`, filtering out the bot user from entrant lists, selecting a random winner, and supporting post-draw rerolls by message ID. * **Dynamic Polling Suite:** Five preset multi-option reaction poll templates (`$poll` through `$poll5`) plus five custom-emoji poll builders (`$create_poll` through `$create_poll5`) accepting variable `discord.Emoji` arguments. * **Server Utilities & Auditing:** Real-time deleted message recovery (`$snipe` via `on_message_delete`), interactive 2-stage custom embed creator (`$embed`), timed AFK status with automatic nickname modification and restoration (`$afk`, `$afkoff` using a custom `s`/`m`/`h`/`d` duration parser), live counters (`$count`, `$countdown`), math embeds (`$add`, `$subtract`, `$multiply`, `$divide`), WebSocket latency checks (`$ping`), comprehensive 12-field guild diagnostics (`$serverinfo`), member profile cards (`$memberinfo`, `$pfp`), and an **11-command categorized help menu** (`$help`, `$helptools`/`2`, `$helpfun`/`2`, `$helpmath`, `$helpmusic`, `$helpcurrency`, `$helpminigames`, `$helpmemes`, `$info`).

---

## Technical Concepts & Engineering Patterns

| Concept | Implementation in Codebase |
| :--- | :--- |
| **Asynchronous Concurrency** | Non-blocking `asyncio` coroutines (`async`/`await`) enabling simultaneous API requests, multi-user minigame sessions, AFK timers, and timed giveaways without stalling the main gateway heartbeat. |
| **Multi-Threaded Keep-Alive** | `keep_alive.py` isolates a blocking `Flask` WSGI HTTP server (`0.0.0.0:8080`) on a separate `threading.Thread` so free-tier cloud containers (Replit/Heroku) stay alive 24/7 alongside Discord's async event loop. |
| **Rate Limiting & Fault Tolerance** | Per-user token-bucket cooldowns (`@commands.cooldown(1, seconds, BucketType.user)`) paired with localized `@<cmd>.error` handlers catching `CommandOnCooldown`, `MissingPermissions`, `BadArgument`, and `asyncio.TimeoutError`. |
| **Type Converters & Greedy Parsing** | Leverages `discord.py` type annotations (`discord.Member`, `discord.Role`, `discord.TextChannel`, `discord.Emoji`), custom `convert()` duration parsing, and `commands.Greedy[discord.Member]` for multi-target inputs. |
| **Event-Driven State Management** | Combines gateway events (`on_ready`, `on_message_delete`, `on_raw_reaction_add`) with in-memory channel dictionaries and persistent JSON serialization (`amounts.json`). |

---

## Repository File Breakdown

| File | Role & Implementation Details |
| :--- | :--- |
| **`main.py`** | Monolithic core application (~1,450 lines in this archived snapshot). Initializes Discord Intents, a 21-color embed palette dictionary, gateway event listeners, 100+ active and prototyped commands, external REST API consumers, FFmpeg audio streaming, cooldown error handlers, and JSON state persistence. |
| **`keep_alive.py`** | Lightweight multi-threaded `Flask` server exposing an HTTP health-check endpoint (`/`) on port `8080`, invoked prior to `bot.run(TOKEN)` to keep cloud hosting instances continuously online. |
| **`pyproject.toml`** | Poetry dependency manifest pinning the original Python 3.8 runtime and core libraries (`discord.py` v1.x, `aiohttp`, `requests`, `flask`, `youtube-dl`, `pyfiglet`). |
| **`.gitignore`** | Excludes credentials (`.env`), runtime user ledgers (`amounts.json`), downloaded voice audio caches (`*.mp3`), and legacy IDE/Replit configuration artifacts. |

---

## Engineering Retrospective

Building, scaling, and eventually watching a two-year live application break taught me foundational engineering lessons before I ever stepped into a formal computer science class:

1. **Upstream Platform & Dependency Risk:** In August 2021, the lead maintainer of `discord.py` archived the project during Discord's mandatory migration to Slash Commands and privileged intents, breaking v1.x bots across the ecosystem. Experiencing a hard platform sunset firsthand taught me to evaluate dependency health, abstract external APIs behind clean interfaces, and design resilient systems that aren't tightly coupled to a single vendor.
2. **Modular Architecture (Monolith to Cogs):** Packing 100+ commands into a single `main.py` made debugging and scaling increasingly difficult. If rebuilding Geeko today, I would decompose features into domain-specific `discord.py` Cogs (`cogs/moderation.py`, `cogs/music.py`, `cogs/economy.py`, `cogs/games.py`) with a shared global error handler instead of duplicated per-command `@error` functions.
3. **Async Consistency & Transactional Storage:** A few early commands mixed synchronous `requests.get()` calls inside `async def` handlers and relied on flat-file JSON (`amounts.json`) for currency state. Modernizing this would standardize all network I/O on a shared `aiohttp.ClientSession` and replace flat JSON files with async SQLite (`aiosqlite`) or PostgreSQL to guarantee concurrency safety and prevent data corruption.
4. **Cloud Security & Secret Hygiene:** Developing on free-tier public cloud workspaces (Replit) introduced me early to the real-world risks of public source visibility, credential exposure, and access control—cementing strict habits around environment variables (`.env`), secret rotation, and principle-of-least-privilege permissions.

---

## License

This archived project is released under the **MIT License**.
