# Slay the Spire 2D Viewer — Simulation Trace & API Schema

This document defines the exact JSON contract produced by `engine/sts_trace_runner` (compiled against `sts_lightspeed`) and served by `server.py`.

---

## 1. HTTP API (`server.py`)

Default port: `8765` (configurable via `--port <N>` or `PORT` env var).

| Method & Path | Response | Notes |
|---|---|---|
| `GET /` | `web/index.html` + static assets from `web/` | 2D presentation layer |
| `GET /cards/<file>.svg` | SVG files from `ironclad-cards-svg/cards/` | Matches `<enum_id.toLowerCase()>.svg` for all 75 Ironclad cards |
| `GET /api/manifest` | JSON from `ironclad-cards-svg/manifest.json` | 75 Ironclad cards metadata + SVG paths |
| `GET /api/health` | `{"ok": true}` | Health check (`200 OK`) |
| `POST /api/run` | Full Run Trace JSON (`Cache-Control: no-store`) | JSON body: `{ "seed"?: number \| string, "ascension"?: 0..20, "agent"?: "simple" \| "mcts", "sims"?: number }` |
| `GET /api/run` | Full Run Trace JSON (`Cache-Control: no-store`) | Query params: `?seed=<u64>&ascension=<0-20>&agent=simple\|mcts&sims=<N>` |

### Error Response Format
On invalid parameters or engine failure, `server.py` returns HTTP `400` or `500` with:
```json
{ "ok": false, "error": "description" }
```

---

## 2. Top-Level Run Trace JSON

```json
{
  "meta": {
    "seed": 123456789012,
    "seed_str": "1A2B3C4D5",
    "ascension": 0,
    "agent": "simple",
    "sims": 200,
    "character": "IRONCLAD",
    "outcome": "VICTORY",
    "final_floor": 51,
    "final_act": 3,
    "total_turns": 138,
    "total_cards_played": 412,
    "duration_ms": 12
  },
  "maps": [
    {
      "act": 1,
      "boss": "THE_GUARDIAN",
      "boss_name": "The Guardian",
      "nodes": [
        { "x": 0, "y": 0, "room": "MONSTER", "has_emerald_key": false }
      ],
      "edges": [
        [0, 0, 1, 1]
      ]
    }
  ],
  "events": [ ... ]
}
```

### `meta` Fields
- `seed` (`number`): 64-bit unsigned integer seed (auto-generated seeds stay within JS safe integer range `< 2^52`).
- `seed_str` (`string`): Official Slay the Spire base-35 seed string (`SeedHelper::getString`).
- `ascension` (`number`): `0`..`20`.
- `agent` (`string`): `"simple"` or `"mcts"`.
- `sims` (`number`): MCTS simulation budget per search step (relevant when `agent == "mcts"`, default `200`).
- `character` (`string`): `"IRONCLAD"`.
- `outcome` (`string`): `"VICTORY"` or `"DEFEAT"`.
- `final_floor` (`number`): Final floor reached (`0`..`56`).
- `final_act` (`number`): Final Act reached (`1`..`4`).
- `total_turns` (`number`): Total combat turns across the run.
- `total_cards_played` (`number`): Total cards played across all battles.
- `duration_ms` (`number`): Wall-clock simulation duration in milliseconds.

### `maps[]` Fields
One entry per Act reached during the run (`act`: `1`, `2`, `3`, and `4` if entered).
- `act` (`number`): `1`..`4`.
- `boss` (`string`): Boss `MonsterEncounter` enum string (e.g. `"SLIME_BOSS"`, `"THE_GUARDIAN"`, `"HEXAGHOST"`, `"AUTOMATON"`, `"COLLECTOR"`, `"CHAMP"`, `"AWAKENED_ONE"`, `"TIME_EATER"`, `"DONU_AND_DECA"`, `"THE_HEART"`).
- `boss_name` (`string`): Display name (e.g. `"The Guardian"`).
- `nodes` (`Array<{ x: number, y: number, room: string, has_emerald_key: boolean }>`):
  - `x`: column `0`..`6`
  - `y`: row `0`..`14` (Act 4 has `y` `0`..`3`)
  - `room`: `"MONSTER" | "ELITE" | "EVENT" | "REST" | "SHOP" | "TREASURE" | "BOSS"`
  - `has_emerald_key`: `true` if this node is the burning/super elite.
- `edges` (`Array<[x1, y1, x2, y2]>`): Directed edges from `(x1, y1)` upward to `(x2, y2)`. Note: row `14` nodes connect implicitly to the Act Boss node (`y: 15, x: 3`).

---

## 3. Shared Data Structures

### `CardItem`
```json
{
  "enum_id": "STRIKE_RED",
  "name": "Strike",
  "upgraded": false,
  "cost": 1,
  "type": "ATTACK",
  "rarity": "BASIC",
  "color": "RED"
}
```
- **`enum_id` & SVG Mapping**: `enum_id.toLowerCase() + ".svg"` maps 1:1 to `/cards/<enum_id>.svg` for all 75 Ironclad cards in `/api/manifest` (e.g. `"STRIKE_RED"` -> `/cards/strike_red.svg`, `"DEFEND_RED"` -> `/cards/defend_red.svg`, `"BASH"` -> `/cards/bash.svg`).
- **Status / Curse / Colorless Cards**: Cards like `"WOUND"`, `"BURN"`, `"DAZED"`, `"SLIMED"`, `"VOID"`, `"ASCENDERS_BANE"`, `"INJURY"`, `"APOTHEOSIS"`, etc. have valid `enum_id`, `name`, `type`, `rarity`, `color`, `cost`, but do NOT have SVGs in `/cards/`. The UI should check against `/api/manifest` and render a styled fallback card frame for cards not in the manifest.
- `cost`: Effective integer energy cost (`-1` = `X` cost, `-2` = unplayable Status, `-3` = unplayable Curse). In combat hand, reflects `costForTurn` (or `0` when free-to-play).
- `type`: `"ATTACK" | "SKILL" | "POWER" | "STATUS" | "CURSE"`.
- `rarity`: `"BASIC" | "COMMON" | "UNCOMMON" | "RARE" | "SPECIAL" | "CURSE"`.
- `color`: `"RED" | "COLORLESS" | "CURSE"`.

### `RelicItem`
```json
{
  "id": "BURNING_BLOOD",
  "name": "Burning Blood",
  "counter": -1
}
```
- `id`: Upper-snake enum ID (`sts::relicEnumNames`).
- `name`: Display name (`sts::relicNames`).
- `counter`: Integer counter for stateful relics, or `-1` when unused.

### `PotionItem`
```json
{
  "id": "FIRE_POTION",
  "name": "Fire Potion",
  "slot": 0
}
```
- Only occupied slots are present in `potions[]`. Use `potion_capacity` to render empty slots.

### `PowerItem`
```json
{
  "id": "VULNERABLE",
  "name": "Vulnerable",
  "amount": 2,
  "is_debuff": true
}
```

### `CombatPlayer`
```json
{
  "hp": 74,
  "max_hp": 80,
  "block": 5,
  "energy": 2,
  "max_energy": 3,
  "gold": 99,
  "potion_capacity": 3,
  "hand": [ /* CardItem[] */ ],
  "draw_count": 5,
  "discard_count": 1,
  "exhaust_count": 0,
  "powers": [ /* PowerItem[] */ ],
  "relics": [ /* RelicItem[] */ ],
  "potions": [ /* PotionItem[] */ ]
}
```

### `MonsterState`
```json
{
  "idx": 0,
  "id": "JAW_WORM",
  "name": "Jaw Worm",
  "hp": 42,
  "max_hp": 42,
  "block": 0,
  "alive": true,
  "intent": "ATTACK",
  "move_id": "JAW_WORM_CHOMP",
  "move_name": "Chomp",
  "intent_dmg": 11,
  "intent_hits": 1,
  "powers": [ /* PowerItem[] */ ]
}
```
- `idx`: Engine slot index (`0`..`4`). Always match `target_idx` / `monster_idx` against `monster.idx` (not array position, because multi-slot bosses like Collector/Automaton/Reptomancer can have sparse slots).
- `id`: Upper-snake `MonsterId` enum string (e.g. `"JAW_WORM"`, `"CULTIST"`, `"RED_LOUSE"`, `"GREMLIN_NOB"`, `"THE_GUARDIAN"`, `"SLIME_BOSS"`, `"HEXAGHOST"`).
- `intent`: One of `"ATTACK"`, `"ATTACK_DEBUFF"`, `"ATTACK_BUFF"`, `"ATTACK_DEFEND"`, `"BUFF"`, `"DEBUFF"`, `"DEFEND"`, `"DEFEND_BUFF"`, `"SLEEP"`, `"STUNNED"`, `"ESCAPE"`, `"UNKNOWN"`.
- `intent_dmg`: Calculated per-hit damage against the player (includes Strength, Weak, Vulnerable), or `0` for non-attacks.
- `intent_hits`: Number of hits (`1`, `2`, `6`, etc.), or `0` for non-attacks.

---

## 4. Chronological `events[]` Specification

Every event includes:
- `seq` (`number`): Strictly increasing 0-based index (`0, 1, 2, ...`).
- `type` (`string`): Event type discriminator listed below.
- `act` (`number`): Current Act (`1`..`4`).
- `floor` (`number`): Current floor (`0`..`56`).

### 4.1 `run_start`
Emitted once at the start of the run.
```json
{
  "seq": 0,
  "type": "run_start",
  "act": 1,
  "floor": 0,
  "hp": 80,
  "max_hp": 80,
  "gold": 99,
  "potion_capacity": 3,
  "deck": [ /* CardItem[] */ ],
  "relics": [ /* RelicItem[] */ ],
  "potions": [ /* PotionItem[] */ ]
}
```

### 4.2 `act_start`
Emitted at the start of Act 1 and whenever transitioning to a new Act.
```json
{
  "seq": 1,
  "type": "act_start",
  "act": 1,
  "floor": 0,
  "boss": "THE_GUARDIAN",
  "boss_name": "The Guardian"
}
```

### 4.3 `map_move`
Emitted whenever the player climbs to the next map node (including entering the Act Boss at `y: 15, x: 3`).
```json
{
  "seq": 3,
  "type": "map_move",
  "act": 1,
  "floor": 1,
  "x": 2,
  "y": 0,
  "room": "MONSTER",
  "hp": 80,
  "max_hp": 80,
  "gold": 99
}
```

### 4.4 Non-Combat Rooms
All non-combat room events share a common snapshot tail (`hp`, `max_hp`, `gold`, `potion_capacity`, `deck`, `relics`, `potions`) and descriptive fields (`title`, `choice_text`, `picked_item`).

#### `neow`
```json
{
  "seq": 2,
  "type": "neow",
  "act": 1,
  "floor": 0,
  "title": "Neow's Blessing",
  "choice_text": "Obtain 100 gold.",
  "offered_options": [
    "Obtain 100 gold.",
    "Max Hp +10%.",
    "Lose all gold. Obtain a random rare relic.",
    "Lose your starter relic. Obtain a random boss relic."
  ],
  "offered_cards": [ /* CardItem[] (if card select occurred) */ ],
  "offered_relics": [ /* RelicItem[] (if relic gained) */ ],
  "picked_item": "Obtain 100 gold.",
  "hp": 80, "max_hp": 80, "gold": 199, "potion_capacity": 3,
  "deck": [], "relics": [], "potions": []
}
```

#### `event`
```json
{
  "seq": 24,
  "type": "event",
  "act": 1,
  "floor": 4,
  "event_id": "BIG_FISH",
  "title": "Big Fish",
  "choice_text": "Banana: Heal 26 HP",
  "offered_cards": [],
  "offered_relics": [],
  "picked_item": "Option 1",
  "hp": 78, "max_hp": 80, "gold": 132, "potion_capacity": 3,
  "deck": [], "relics": [], "potions": []
}
```

#### `campfire`
```json
{
  "seq": 50,
  "type": "campfire",
  "act": 1,
  "floor": 7,
  "title": "Rest Site",
  "action": "SMITH",
  "choice_text": "Smith: Upgraded Bash+",
  "offered_cards": [ /* CardItem[] */ ],
  "picked_item": "Bash+",
  "picked_card": { "enum_id": "BASH", "name": "Bash", "upgraded": true, "cost": 2, "type": "ATTACK", "rarity": "BASIC", "color": "RED" },
  "hp_delta": 0,
  "hp": 68, "max_hp": 80, "gold": 145, "potion_capacity": 3,
  "deck": [], "relics": [], "potions": []
}
```
`action`: `"REST" | "SMITH" | "RECALL" | "LIFT" | "TOKE" | "DIG" | "SKIP"`.

#### `shop`
Emitted for each purchase/removal made in the shop, or once with `picked_item: "Leave Shop"` if nothing was bought.
```json
{
  "seq": 62,
  "type": "shop",
  "act": 1,
  "floor": 9,
  "title": "Merchant's Shop",
  "choice_text": "Bought Shrug It Off (52g)",
  "offered_cards": [ { "enum_id": "SHRUG_IT_OFF", "name": "Shrug It Off", "upgraded": false, "cost": 1, "type": "SKILL", "rarity": "COMMON", "color": "RED", "price": 52 } ],
  "offered_relics": [ { "id": "VAJRA", "name": "Vajra", "counter": -1, "price": 154 } ],
  "offered_potions": [ { "id": "FIRE_POTION", "name": "Fire Potion", "slot": 0, "price": 50 } ],
  "remove_cost": 75,
  "picked_item": "Shrug It Off",
  "picked_card": { /* CardItem | null */ },
  "gold_spent": 52,
  "hp": 68, "max_hp": 80, "gold": 93, "potion_capacity": 3,
  "deck": [], "relics": [], "potions": []
}
```

#### `treasure`
```json
{
  "seq": 70,
  "type": "treasure",
  "act": 1,
  "floor": 9,
  "title": "Treasure Chest",
  "chest_size": "MEDIUM",
  "choice_text": "Opened Medium Chest: Anchor",
  "offered_relics": [ { "id": "ANCHOR", "name": "Anchor", "counter": -1 } ],
  "picked_item": "Anchor",
  "hp": 68, "max_hp": 80, "gold": 118, "potion_capacity": 3,
  "deck": [], "relics": [], "potions": []
}
```

#### `card_reward`
Emitted for post-combat (or event) reward screens showing offered cards (and any gold/relics/potions collected) and the AI's card choice (or skip).
```json
{
  "seq": 19,
  "type": "card_reward",
  "act": 1,
  "floor": 1,
  "title": "Combat Rewards",
  "choice_text": "Picked Pommel Strike (+14g)",
  "gold_gained": 14,
  "offered_cards": [ /* CardItem[3..4] */ ],
  "offered_relics": [ /* RelicItem[] */ ],
  "offered_potions": [ /* PotionItem[] */ ],
  "picked_item": "Pommel Strike",
  "picked_card": { /* CardItem | null */ },
  "skipped": false,
  "hp": 76, "max_hp": 80, "gold": 113, "potion_capacity": 3,
  "deck": [], "relics": [], "potions": []
}
```

#### `boss_relic`
```json
{
  "seq": 150,
  "type": "boss_relic",
  "act": 1,
  "floor": 16,
  "title": "Boss Chest",
  "choice_text": "Picked Coffee Dripper",
  "offered_relics": [ /* RelicItem[3] */ ],
  "picked_item": "Coffee Dripper",
  "picked_relic": { "id": "COFFEE_DRIPPER", "name": "Coffee Dripper", "counter": -1 },
  "hp": 80, "max_hp": 80, "gold": 210, "potion_capacity": 3,
  "deck": [], "relics": [], "potions": []
}
```

### 4.5 Combat Events

#### `battle_start`
Emitted after battle initialization (relics/pre-battle actions done, Turn 1 hand drawn, monster intents rolled).
```json
{
  "seq": 4,
  "type": "battle_start",
  "act": 1,
  "floor": 1,
  "room": "MONSTER",
  "encounter": "JAW_WORM",
  "encounter_name": "Jaw Worm",
  "is_burning_elite": false,
  "player": { /* CombatPlayer */ },
  "monsters": [ /* MonsterState[] */ ]
}
```

#### `turn_start`
Emitted at the start of every player turn (`turn`: 1, 2, 3, ...), with fresh hand and monster intents.
```json
{
  "seq": 5,
  "type": "turn_start",
  "act": 1,
  "floor": 1,
  "turn": 1,
  "player": { /* CombatPlayer */ },
  "draw_count": 5,
  "discard_count": 0,
  "exhaust_count": 0,
  "monsters": [ /* MonsterState[] */ ]
}
```

#### `card_play`
Emitted for each card played by the AI.
```json
{
  "seq": 6,
  "type": "card_play",
  "act": 1,
  "floor": 1,
  "turn": 1,
  "card": { /* CardItem */ },
  "hand_idx": 2,
  "target_idx": 0,
  "dmg_dealt": 8,
  "block_gained": 0,
  "hp_delta": 0,
  "player": { /* CombatPlayer (post-play state) */ },
  "monsters": [ /* MonsterState[] (post-play state) */ ]
}
```
- `target_idx`: Targeted monster's `idx`, or `-1` if untargeted / AoE / self-targeted.
- `dmg_dealt`: Total damage dealt across all monsters (HP lost + monster block stripped).
- `block_gained`: Net player block gained (`max(0, block_after - block_before)`).
- `hp_delta`: Net player HP delta (`hp_after - hp_before`).

#### `potion_use`
Emitted when the AI drinks a potion in combat.
```json
{
  "seq": 10,
  "type": "potion_use",
  "act": 1,
  "floor": 16,
  "turn": 1,
  "potion_id": "FIRE_POTION",
  "potion_name": "Fire Potion",
  "target_idx": 0,
  "dmg_dealt": 20,
  "block_gained": 0,
  "hp_delta": 0,
  "player": { /* CombatPlayer */ },
  "monsters": [ /* MonsterState[] */ ]
}
```

#### `monster_turn`
Emitted for **each individual living monster** that takes a turn during the Enemy Turn phase.
```json
{
  "seq": 9,
  "type": "monster_turn",
  "act": 1,
  "floor": 1,
  "turn": 1,
  "monster_idx": 0,
  "monster_id": "JAW_WORM",
  "monster_name": "Jaw Worm",
  "move_id": "JAW_WORM_CHOMP",
  "move_name": "Chomp",
  "intent": "ATTACK",
  "dmg_to_player": 6,
  "blocked_dmg": 5,
  "player": { /* CombatPlayer (post-monster-action state) */ },
  "monsters": [ /* MonsterState[] (post-monster-action state) */ ]
}
```
- `dmg_to_player`: Unblocked HP lost by player (`max(0, hp_before - hp_after)`).
- `blocked_dmg`: Damage absorbed by player block (`max(0, block_before - block_after)`).

#### `battle_end`
Emitted once immediately after battle finishes (after post-battle relic heals like Burning Blood).
```json
{
  "seq": 18,
  "type": "battle_end",
  "act": 1,
  "floor": 1,
  "room": "MONSTER",
  "encounter": "JAW_WORM",
  "encounter_name": "Jaw Worm",
  "outcome": "VICTORY",
  "turns": 3,
  "hp": 76,
  "max_hp": 80,
  "gold": 99,
  "potion_capacity": 3,
  "deck": [ /* CardItem[] */ ],
  "relics": [ /* RelicItem[] */ ],
  "potions": [ /* PotionItem[] */ ]
}
```

### 4.6 `run_end`
Always the **final** event in `events[]`.
```json
{
  "seq": 999,
  "type": "run_end",
  "act": 3,
  "floor": 51,
  "outcome": "VICTORY",
  "final_floor": 51,
  "final_act": 3,
  "hp": 54,
  "max_hp": 80,
  "gold": 312,
  "potion_capacity": 3,
  "deck": [ /* CardItem[] */ ],
  "relics": [ /* RelicItem[] */ ],
  "potions": [ /* PotionItem[] */ ],
  "total_turns": 138,
  "total_cards_played": 412
}
```
