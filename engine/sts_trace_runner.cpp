#include <algorithm>
#include <array>
#include <bitset>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <iostream>
#include <limits>
#include <map>
#include <random>
#include <sstream>
#include <string>
#include <unordered_map>
#include <vector>

#include "nlohmann/json.hpp"

#include "combat/BattleContext.h"
#include "combat/CardInstance.h"
#include "combat/Monster.h"
#include "combat/MonsterGroup.h"
#include "combat/Player.h"
#include "constants/Cards.h"
#include "constants/CharacterClasses.h"
#include "constants/Events.h"
#include "constants/MonsterEncounters.h"
#include "constants/MonsterIds.h"
#include "constants/MonsterMoves.h"
#include "constants/MonsterStatusEffects.h"
#include "constants/PlayerStatusEffects.h"
#include "constants/Potions.h"
#include "constants/Relics.h"
#include "constants/Rooms.h"
#include "game/Card.h"
#include "game/Deck.h"
#include "game/Game.h"
#include "game/GameContext.h"
#include "game/Map.h"
#include "game/Neow.h"
#include "game/Rewards.h"
#include "game/Shop.h"
#include "sim/search/Action.h"
#include "sim/search/BattleScumSearcher2.h"
#include "sim/search/ExpertKnowledge.h"
#include "sim/search/GameAction.h"
#include "sim/search/SimpleAgent.h"

using json = nlohmann::json;
using namespace sts;

namespace {

// ---------------------------------------------------------------------------
// String / enum helpers
// ---------------------------------------------------------------------------

std::string titleCaseWords(const std::string &snake) {
    std::string out;
    out.reserve(snake.size());
    bool cap = true;
    for (char ch : snake) {
        if (ch == '_') {
            out.push_back(' ');
            cap = true;
        } else if (cap) {
            out.push_back(static_cast<char>(std::toupper(static_cast<unsigned char>(ch))));
            cap = false;
        } else {
            out.push_back(static_cast<char>(std::tolower(static_cast<unsigned char>(ch))));
        }
    }
    return out;
}

std::string getPrettyMonsterName(MonsterId mid) {
    if (mid == MonsterId::INVALID) return "Unknown";
    std::string raw = monsterIdStrings[static_cast<int>(mid)];
    if (raw.size() > 2 && raw[raw.size() - 2] == '_') {
        char sz = raw.back();
        if (sz == 'S' || sz == 'M' || sz == 'L') {
            return titleCaseWords(raw.substr(0, raw.size() - 2)) + " (" + sz + ")";
        }
    }
    return titleCaseWords(raw);
}

std::string getPrettyMoveName(MonsterId mid, MonsterMoveId move) {
    if (move == MMID::INVALID) {
        return "Unknown";
    }
    std::string moveStr = monsterMoveStrings[static_cast<int>(move)];
    if (mid != MonsterId::INVALID) {
        std::string prefix = std::string(monsterIdStrings[static_cast<int>(mid)]) + "_";
        if (moveStr.size() > prefix.size() && moveStr.compare(0, prefix.size(), prefix) == 0) {
            moveStr = moveStr.substr(prefix.size());
        }
    }
    return titleCaseWords(moveStr);
}

std::string getMonsterIntentString(MonsterMoveId move) {
    if (move == MMID::INVALID) {
        return "UNKNOWN";
    }
    switch (move) {
        // Sleep / Stunned / Escape
        case MMID::LAGAVULIN_SLEEP:
            return "SLEEP";
        case MMID::BRONZE_AUTOMATON_STUNNED:
        case MMID::BYRD_STUNNED:
        case MMID::SHELLED_PARASITE_STUNNED:
            return "STUNNED";
        case MMID::GENERIC_ESCAPE_MOVE:
        case MMID::LOOTER_ESCAPE:
        case MMID::MUGGER_ESCAPE:
            return "ESCAPE";

        // Attack + Debuff
        case MMID::ACID_SLIME_L_CORROSIVE_SPIT:
        case MMID::ACID_SLIME_M_CORROSIVE_SPIT:
        case MMID::AWAKENED_ONE_SLUDGE:
        case MMID::BLUE_SLAVER_RAKE:
        case MMID::CHOSEN_DEBILITATE:
        case MMID::FAT_GREMLIN_SMASH:
        case MMID::GREMLIN_NOB_SKULL_BASH:
        case MMID::HEXAGHOST_INFERNO:
        case MMID::HEXAGHOST_SEAR:
        case MMID::MYSTIC_ATTACK_DEBUFF:
        case MMID::RED_SLAVER_SCRAPE:
        case MMID::SHELLED_PARASITE_FELL:
        case MMID::SNECKO_TAIL_WHIP:
        case MMID::SPHERIC_GUARDIAN_ATTACK_DEBUFF:
        case MMID::SPIKE_SLIME_L_FLAME_TACKLE:
        case MMID::SPIKE_SLIME_M_FLAME_TACKLE:
        case MMID::SPIRE_SHIELD_BASH:
        case MMID::SPIRE_SPEAR_BURN_STRIKE:
        case MMID::TASKMASTER_SCOURING_WHIP:
        case MMID::THE_CHAMP_FACE_SLAP:
        case MMID::TIME_EATER_HEAD_SLAM:
        case MMID::WRITHING_MASS_WITHER:
            return "ATTACK_DEBUFF";

        // Attack + Defend
        case MMID::JAW_WORM_THRASH:
        case MMID::SPHERIC_GUARDIAN_HARDEN:
        case MMID::SPIRE_SHIELD_SMASH:
        case MMID::THE_GUARDIAN_TWIN_SLAM:
        case MMID::WRITHING_MASS_FLAIL:
            return "ATTACK_DEFEND";

        // Attack + Buff
        case MMID::ORB_WALKER_LASER:
        case MMID::SHELLED_PARASITE_SUCK:
            return "ATTACK_BUFF";

        // Defend / Defend + Buff
        case MMID::CENTURION_DEFEND:
        case MMID::DARKLING_HARDEN:
        case MMID::LOOTER_SMOKE_BOMB:
        case MMID::MUGGER_SMOKE_BOMB:
        case MMID::SHIELD_GREMLIN_PROTECT:
        case MMID::SPIRE_SHIELD_FORTIFY:
        case MMID::THE_GUARDIAN_CHARGING_UP:
            return "DEFEND";

        case MMID::BRONZE_ORB_SUPPORT_BEAM:
        case MMID::DECA_SQUARE_OF_PROTECTION:
        case MMID::HEXAGHOST_INFLAME:
        case MMID::JAW_WORM_BELLOW:
        case MMID::SPHERIC_GUARDIAN_ACTIVATE:
        case MMID::THE_CHAMP_DEFENSIVE_STANCE:
        case MMID::THE_GUARDIAN_DEFENSIVE_MODE:
        case MMID::TIME_EATER_RIPPLE:
            return "DEFEND_BUFF";

        // Debuff
        case MMID::ACID_SLIME_L_LICK:
        case MMID::ACID_SLIME_M_LICK:
        case MMID::ACID_SLIME_S_LICK:
        case MMID::BEAR_BEAR_HUG:
        case MMID::BRONZE_ORB_STASIS:
        case MMID::CHOSEN_DRAIN:
        case MMID::CHOSEN_HEX:
        case MMID::CORRUPT_HEART_DEBILITATE:
        case MMID::GIANT_HEAD_GLARE:
        case MMID::GREEN_LOUSE_SPIT_WEB:
        case MMID::LAGAVULIN_SIPHON_SOUL:
        case MMID::NEMESIS_DEBUFF:
        case MMID::RED_SLAVER_ENTANGLE:
        case MMID::REPULSOR_REPULSE:
        case MMID::ROMEO_MOCK:
        case MMID::SENTRY_BOLT:
        case MMID::SLIME_BOSS_GOOP_SPRAY:
        case MMID::SNAKE_PLANT_ENFEEBLING_SPORES:
        case MMID::SNECKO_PERPLEXING_GLARE:
        case MMID::SPIKE_SLIME_L_LICK:
        case MMID::SPIKE_SLIME_M_LICK:
        case MMID::SPIRE_GROWTH_CONSTRICT:
        case MMID::THE_CHAMP_TAUNT:
        case MMID::THE_COLLECTOR_MEGA_DEBUFF:
        case MMID::THE_GUARDIAN_VENT_STEAM:
        case MMID::THE_MAW_ROAR:
        case MMID::WRITHING_MASS_IMPLANT:
            return "DEBUFF";

        // Buff / Summon / Split
        case MMID::ACID_SLIME_L_SPLIT:
        case MMID::AWAKENED_ONE_REBIRTH:
        case MMID::BRONZE_AUTOMATON_BOOST:
        case MMID::BRONZE_AUTOMATON_SPAWN_ORBS:
        case MMID::BYRD_CAW:
        case MMID::BYRD_FLY:
        case MMID::CORRUPT_HEART_BUFF:
        case MMID::CULTIST_INCANTATION:
        case MMID::DARKLING_REINCARNATE:
        case MMID::DARKLING_REGROW:
        case MMID::DONU_CIRCLE_OF_POWER:
        case MMID::FUNGI_BEAST_GROW:
        case MMID::GREMLIN_LEADER_ENCOURAGE:
        case MMID::GREMLIN_LEADER_RALLY:
        case MMID::GREMLIN_NOB_BELLOW:
        case MMID::GREMLIN_WIZARD_CHARGING:
        case MMID::HEXAGHOST_ACTIVATE:
        case MMID::MYSTIC_HEAL:
        case MMID::MYSTIC_BUFF:
        case MMID::RED_LOUSE_GROW:
        case MMID::REPTOMANCER_SUMMON:
        case MMID::SLIME_BOSS_PREPARING:
        case MMID::SLIME_BOSS_SPLIT:
        case MMID::SPIKER_SPIKE:
        case MMID::SPIKE_SLIME_L_SPLIT:
        case MMID::SPIRE_SPEAR_PIERCER:
        case MMID::THE_CHAMP_GLOAT:
        case MMID::THE_CHAMP_ANGER:
        case MMID::THE_COLLECTOR_BUFF:
        case MMID::THE_COLLECTOR_SPAWN:
        case MMID::THE_MAW_DROOL:
        case MMID::TIME_EATER_HASTE:
            return "BUFF";

        case MMID::EXPLODER_EXPLODE:
            return "ATTACK";

        default:
            return isMoveAttack(move) ? "ATTACK" : "UNKNOWN";
    }
}

const char *getMonsterStatusId(MonsterStatus s) {
    switch (s) {
        case MS::ARTIFACT: return "ARTIFACT";
        case MS::BLOCK_RETURN: return "BLOCK_RETURN";
        case MS::CHOKED: return "CHOKED";
        case MS::CORPSE_EXPLOSION: return "CORPSE_EXPLOSION";
        case MS::LOCK_ON: return "LOCK_ON";
        case MS::MARK: return "MARK";
        case MS::METALLICIZE: return "METALLICIZE";
        case MS::PLATED_ARMOR: return "PLATED_ARMOR";
        case MS::POISON: return "POISON";
        case MS::REGEN: return "REGEN";
        case MS::SHACKLED: return "SHACKLED";
        case MS::STRENGTH: return "STRENGTH";
        case MS::VULNERABLE: return "VULNERABLE";
        case MS::WEAK: return "WEAK";
        case MS::ANGRY: return "ANGRY";
        case MS::BEAT_OF_DEATH: return "BEAT_OF_DEATH";
        case MS::CURIOSITY: return "CURIOSITY";
        case MS::CURL_UP: return "CURL_UP";
        case MS::ENRAGE: return "ENRAGE";
        case MS::FADING: return "FADING";
        case MS::FLIGHT: return "FLIGHT";
        case MS::GENERIC_STRENGTH_UP: return "GENERIC_STRENGTH_UP";
        case MS::INTANGIBLE: return "INTANGIBLE";
        case MS::MALLEABLE: return "MALLEABLE";
        case MS::MODE_SHIFT: return "MODE_SHIFT";
        case MS::RITUAL: return "RITUAL";
        case MS::SLOW: return "SLOW";
        case MS::SPORE_CLOUD: return "SPORE_CLOUD";
        case MS::THIEVERY: return "THIEVERY";
        case MS::THORNS: return "THORNS";
        case MS::TIME_WARP: return "TIME_WARP";
        case MS::INVINCIBLE: return "INVINCIBLE";
        case MS::REACTIVE: return "REACTIVE";
        case MS::SHARP_HIDE: return "SHARP_HIDE";
        case MS::ASLEEP: return "ASLEEP";
        case MS::BARRICADE: return "BARRICADE";
        case MS::MINION: return "MINION";
        case MS::MINION_LEADER: return "MINION_LEADER";
        case MS::PAINFUL_STABS: return "PAINFUL_STABS";
        case MS::REGROW: return "REGROW";
        case MS::SHIFTING: return "SHIFTING";
        case MS::STASIS: return "STASIS";
        default: return "INVALID";
    }
}

bool isMonsterDebuff(MonsterStatus s, int amount) {
    switch (s) {
        case MS::BLOCK_RETURN:
        case MS::CHOKED:
        case MS::CORPSE_EXPLOSION:
        case MS::LOCK_ON:
        case MS::MARK:
        case MS::POISON:
        case MS::SHACKLED:
        case MS::VULNERABLE:
        case MS::WEAK:
        case MS::SLOW:
            return true;
        case MS::STRENGTH:
            return amount < 0;
        default:
            return false;
    }
}

bool isPlayerDebuff(PlayerStatus s, int amount) {
    switch (s) {
        case PS::DRAW_REDUCTION:
        case PS::FRAIL:
        case PS::VULNERABLE:
        case PS::WEAK:
        case PS::BIAS:
        case PS::CONFUSED:
        case PS::CONSTRICTED:
        case PS::ENTANGLED:
        case PS::FASTING:
        case PS::HEX:
        case PS::LOSE_DEXTERITY:
        case PS::LOSE_STRENGTH:
        case PS::NO_BLOCK:
        case PS::NO_DRAW:
        case PS::WRAITH_FORM:
            return true;
        case PS::STRENGTH:
        case PS::DEXTERITY:
        case PS::FOCUS:
            return amount < 0;
        default:
            return false;
    }
}

std::string getEventEnumId(Event e) {
    // Convert eventIdStrings / enum to clean UPPER_SNAKE
    switch (e) {
        case Event::NEOW: return "NEOW";
        case Event::OMINOUS_FORGE: return "OMINOUS_FORGE";
        case Event::PLEADING_VAGRANT: return "PLEADING_VAGRANT";
        case Event::ANCIENT_WRITING: return "ANCIENT_WRITING";
        case Event::OLD_BEGGAR: return "OLD_BEGGAR";
        case Event::BIG_FISH: return "BIG_FISH";
        case Event::BONFIRE_SPIRITS: return "BONFIRE_SPIRITS";
        case Event::COLOSSEUM: return "COLOSSEUM";
        case Event::CURSED_TOME: return "CURSED_TOME";
        case Event::DEAD_ADVENTURER: return "DEAD_ADVENTURER";
        case Event::DESIGNER_IN_SPIRE: return "DESIGNER_IN_SPIRE";
        case Event::AUGMENTER: return "AUGMENTER";
        case Event::DUPLICATOR: return "DUPLICATOR";
        case Event::FACE_TRADER: return "FACE_TRADER";
        case Event::FALLING: return "FALLING";
        case Event::FORGOTTEN_ALTAR: return "FORGOTTEN_ALTAR";
        case Event::THE_DIVINE_FOUNTAIN: return "THE_DIVINE_FOUNTAIN";
        case Event::GHOSTS: return "GHOSTS";
        case Event::GOLDEN_IDOL: return "GOLDEN_IDOL";
        case Event::GOLDEN_SHRINE: return "GOLDEN_SHRINE";
        case Event::WING_STATUE: return "WING_STATUE";
        case Event::KNOWING_SKULL: return "KNOWING_SKULL";
        case Event::LAB: return "LAB";
        case Event::THE_SSSSSERPENT: return "THE_SSSSSERPENT";
        case Event::LIVING_WALL: return "LIVING_WALL";
        case Event::MASKED_BANDITS: return "MASKED_BANDITS";
        case Event::MATCH_AND_KEEP: return "MATCH_AND_KEEP";
        case Event::MINDBLOOM: return "MINDBLOOM";
        case Event::HYPNOTIZING_COLORED_MUSHROOMS: return "HYPNOTIZING_COLORED_MUSHROOMS";
        case Event::MYSTERIOUS_SPHERE: return "MYSTERIOUS_SPHERE";
        case Event::THE_NEST: return "THE_NEST";
        case Event::NLOTH: return "NLOTH";
        case Event::NOTE_FOR_YOURSELF: return "NOTE_FOR_YOURSELF";
        case Event::PURIFIER: return "PURIFIER";
        case Event::SCRAP_OOZE: return "SCRAP_OOZE";
        case Event::SECRET_PORTAL: return "SECRET_PORTAL";
        case Event::SENSORY_STONE: return "SENSORY_STONE";
        case Event::SHINING_LIGHT: return "SHINING_LIGHT";
        case Event::THE_CLERIC: return "THE_CLERIC";
        case Event::THE_JOUST: return "THE_JOUST";
        case Event::THE_LIBRARY: return "THE_LIBRARY";
        case Event::THE_MAUSOLEUM: return "THE_MAUSOLEUM";
        case Event::THE_MOAI_HEAD: return "THE_MOAI_HEAD";
        case Event::THE_WOMAN_IN_BLUE: return "THE_WOMAN_IN_BLUE";
        case Event::TOMB_OF_LORD_RED_MASK: return "TOMB_OF_LORD_RED_MASK";
        case Event::TRANSMORGRIFIER: return "TRANSMORGRIFIER";
        case Event::UPGRADE_SHRINE: return "UPGRADE_SHRINE";
        case Event::VAMPIRES: return "VAMPIRES";
        case Event::WE_MEET_AGAIN: return "WE_MEET_AGAIN";
        case Event::WHEEL_OF_CHANGE: return "WHEEL_OF_CHANGE";
        case Event::WINDING_HALLS: return "WINDING_HALLS";
        case Event::WORLD_OF_GOOP: return "WORLD_OF_GOOP";
        default: return "EVENT";
    }
}

std::string neowOptionText(const Neow::Option &opt) {
    std::string d = Neow::drawbackStrings[static_cast<int>(opt.d)];
    std::string b = Neow::bonusStrings[static_cast<int>(opt.r)];
    if (!d.empty() && d != "INVALID") {
        return d + " " + b;
    }
    return b;
}

// ---------------------------------------------------------------------------
// JSON Serializers
// ---------------------------------------------------------------------------

CardColor getFixedCardColor(CardId id) {
    switch (id) {
        case CardId::BRUTALITY:
        case CardId::COMBUST:
            return CardColor::RED;
        case CardId::BULLET_TIME:
        case CardId::CONCENTRATE:
            return CardColor::GREEN;
        default:
            return getCardColor(id);
    }
}

json serializeCard(const Card &c) {
    int idInt = static_cast<int>(c.id);
    int cost = getEnergyCost(c.id, c.isUpgraded());
    return json{
        {"enum_id", cardEnumStrings[idInt]},
        {"name", cardNames[idInt]},
        {"upgraded", c.isUpgraded()},
        {"cost", cost},
        {"type", cardTypeStrings[static_cast<int>(c.getType())]},
        {"rarity", cardRarityStrings[static_cast<int>(c.getRarity())]},
        {"color", cardColorStrings[static_cast<int>(getFixedCardColor(c.id))]}
    };
}

json serializeCardInstance(const CardInstance &c, const BattleContext &bc) {
    int idInt = static_cast<int>(c.id);
    int effCost = c.costForTurn;
    if (c.isXCost()) {
        effCost = -1;
    } else if (c.getType() == CardType::STATUS && c.id != CardId::SLIMED) {
        effCost = -2;
    } else if (c.getType() == CardType::CURSE) {
        effCost = -3;
    } else if (c.isFreeToPlay(bc)) {
        effCost = 0;
    }
    return json{
        {"enum_id", cardEnumStrings[idInt]},
        {"name", cardNames[idInt]},
        {"upgraded", c.isUpgraded()},
        {"cost", effCost},
        {"type", cardTypeStrings[static_cast<int>(c.getType())]},
        {"rarity", cardRarityStrings[static_cast<int>(getCardRarity(c.id))]},
        {"color", cardColorStrings[static_cast<int>(getFixedCardColor(c.id))]}
    };
}

json serializeDeck(const Deck &deck) {
    json arr = json::array();
    for (int i = 0; i < deck.size(); ++i) {
        arr.push_back(serializeCard(deck.cards[i]));
    }
    return arr;
}

json serializeRelicItem(RelicId id, int counter = -1) {
    int rInt = static_cast<int>(id);
    return json{
        {"id", relicEnumNames[rInt]},
        {"name", relicNames[rInt]},
        {"counter", counter}
    };
}

json serializeRelics(const RelicContainer &rc) {
    json arr = json::array();
    for (const auto &r : rc.relics) {
        int c = r.data;
        if (c == 0 && r.id != RelicId::HAPPY_FLOWER && r.id != RelicId::INCENSE_BURNER &&
            r.id != RelicId::INK_BOTTLE && r.id != RelicId::NUNCHAKU &&
            r.id != RelicId::PEN_NIB && r.id != RelicId::SUNDIAL &&
            r.id != RelicId::GIRYA && r.id != RelicId::NEOWS_LAMENT &&
            r.id != RelicId::OMAMORI && r.id != RelicId::MATRYOSHKA) {
            c = -1;
        }
        arr.push_back(serializeRelicItem(r.id, c));
    }
    return arr;
}

json serializePotions(const std::array<Potion, 5> &potions, int capacity) {
    json arr = json::array();
    int cap = std::min(capacity, 5);
    for (int i = 0; i < cap; ++i) {
        Potion p = potions[i];
        int pInt = static_cast<int>(p);
        if (pInt >= static_cast<int>(Potion::AMBROSIA) && pInt <= static_cast<int>(Potion::WEAK_POTION)) {
            arr.push_back(json{
                {"id", potionEnumNames[pInt]},
                {"name", potionNames[pInt]},
                {"slot", i}
            });
        }
    }
    return arr;
}

json serializePlayerPowers(const Player &p) {
    json arr = json::array();
    auto addPower = [&](PlayerStatus s, int amt) {
        int idx = static_cast<int>(s);
        arr.push_back(json{
            {"id", playerStatusEnumStrings[idx]},
            {"name", playerStatusStrings[idx]},
            {"amount", amt},
            {"is_debuff", isPlayerDebuff(s, amt)}
        });
    };

    if (p.strength != 0) addPower(PS::STRENGTH, p.strength);
    if (p.dexterity != 0) addPower(PS::DEXTERITY, p.dexterity);
    if (p.artifact != 0) addPower(PS::ARTIFACT, p.artifact);
    if (p.focus != 0) addPower(PS::FOCUS, p.focus);

    for (int i = 1; i < static_cast<int>(PS::THE_BOMB); ++i) {
        auto s = static_cast<PlayerStatus>(i);
        if (s == PS::STRENGTH || s == PS::DEXTERITY || s == PS::ARTIFACT || s == PS::FOCUS) {
            continue;
        }
        if (p.hasStatusRuntime(s)) {
            int amt = 1;
            auto it = p.statusMap.find(s);
            if (it != p.statusMap.end()) {
                amt = it->second;
            }
            addPower(s, amt);
        }
    }

    int bombTotal = static_cast<int>(p.bomb1) + static_cast<int>(p.bomb2) + static_cast<int>(p.bomb3);
    if (bombTotal > 0) {
        addPower(PS::THE_BOMB, bombTotal);
    }
    return arr;
}

json serializeMonsterPowers(const Monster &m) {
    json arr = json::array();
    if (m.strength != 0) {
        arr.push_back(json{
            {"id", "STRENGTH"},
            {"name", "Strength"},
            {"amount", m.strength},
            {"is_debuff", m.strength < 0}
        });
    }
    for (int i = static_cast<int>(MS::ARTIFACT); i <= static_cast<int>(MS::STASIS); ++i) {
        auto s = static_cast<MonsterStatus>(i);
        if (s == MS::STRENGTH) continue;
        if (!m.hasStatusInternal(s)) continue;
        int amt = isBooleanPower(s) ? 1 : m.getStatusInternal(s);
        if (!isBooleanPower(s) && amt == 0) continue;
        arr.push_back(json{
            {"id", getMonsterStatusId(s)},
            {"name", enemyStatusStrings[i]},
            {"amount", amt},
            {"is_debuff", isMonsterDebuff(s, amt)}
        });
    }
    return arr;
}

json serializeCombatPlayer(const BattleContext &bc, const GameContext &gc) {
    json hand = json::array();
    for (int i = 0; i < bc.cards.cardsInHand; ++i) {
        hand.push_back(serializeCardInstance(bc.cards.hand[i], bc));
    }
    return json{
        {"hp", bc.player.curHp},
        {"max_hp", bc.player.maxHp},
        {"block", bc.player.block},
        {"energy", bc.player.energy},
        {"max_energy", static_cast<int>(bc.player.energyPerTurn)},
        {"gold", static_cast<int>(bc.player.gold)},
        {"potion_capacity", bc.potionCapacity},
        {"hand", hand},
        {"draw_count", static_cast<int>(bc.cards.drawPile.size())},
        {"discard_count", static_cast<int>(bc.cards.discardPile.size())},
        {"exhaust_count", static_cast<int>(bc.cards.exhaustPile.size())},
        {"powers", serializePlayerPowers(bc.player)},
        {"relics", serializeRelics(gc.relics)},
        {"potions", serializePotions(bc.potions, bc.potionCapacity)}
    };
}

json serializeMonsters(const BattleContext &bc) {
    json arr = json::array();
    for (int i = 0; i < bc.monsters.monsterCount; ++i) {
        const auto &m = bc.monsters.arr[i];
        if (m.id == MonsterId::INVALID) {
            continue;
        }
        bool alive = !m.isDeadOrEscaped() && !m.isHalfDead() && m.curHp > 0;
        MMID move = m.moveHistory[0];
        std::string intent = alive ? getMonsterIntentString(move) : "UNKNOWN";
        int intentDmg = 0;
        int intentHits = 0;
        if (alive && isMoveAttack(move)) {
            DamageInfo dInfo = m.getMoveBaseDamage(bc);
            if (dInfo.damage > 0 && dInfo.attackCount > 0) {
                intentDmg = m.calculateDamageToPlayer(bc, dInfo.damage);
                intentHits = dInfo.attackCount;
            }
        } else if (alive && move == MMID::EXPLODER_EXPLODE) {
            intentDmg = 30;
            intentHits = 1;
        }
        arr.push_back(json{
            {"idx", i},
            {"id", monsterIdStrings[static_cast<int>(m.id)]},
            {"name", getPrettyMonsterName(m.id)},
            {"hp", std::max(0, m.curHp)},
            {"max_hp", m.maxHp},
            {"block", m.block},
            {"alive", alive},
            {"intent", intent},
            {"move_id", monsterMoveStrings[static_cast<int>(move)]},
            {"move_name", getPrettyMoveName(m.id, move)},
            {"intent_dmg", intentDmg},
            {"intent_hits", intentHits},
            {"powers", serializeMonsterPowers(m)}
        });
    }
    return arr;
}

json serializeMap(const GameContext &gc) {
    json nodes = json::array();
    json edges = json::array();
    const Map &m = *gc.map;
    int maxY = (gc.act == 4) ? 4 : 15;
    for (int y = 0; y < maxY; ++y) {
        for (int x = 0; x < 7; ++x) {
            const auto &node = m.getNode(x, y);
            if (node.room == Room::NONE || node.room == Room::INVALID) {
                continue;
            }
            if (node.edgeCount == 0 && node.parentCount == 0 && node.room != Room::BOSS) {
                continue;
            }
            bool hasEmerald = (m.burningEliteX == x && m.burningEliteY == y);
            nodes.push_back(json{
                {"x", x},
                {"y", y},
                {"room", roomStrings[static_cast<int>(node.room)]},
                {"has_emerald_key", hasEmerald}
            });
            if (y < maxY - 1) {
                for (int e = 0; e < node.edgeCount; ++e) {
                    edges.push_back(json::array({x, y, node.edges[e], y + 1}));
                }
            }
        }
    }
    int bossIdx = static_cast<int>(gc.boss);
    return json{
        {"act", gc.act},
        {"boss", monsterEncounterEnumNames[bossIdx]},
        {"boss_name", monsterEncounterStrings[bossIdx]},
        {"nodes", nodes},
        {"edges", edges}
    };
}

void attachGameSnapshot(json &ev, const GameContext &gc) {
    ev["hp"] = gc.curHp;
    ev["max_hp"] = gc.maxHp;
    ev["gold"] = gc.gold;
    ev["potion_capacity"] = gc.potionCapacity;
    ev["deck"] = serializeDeck(gc.deck);
    ev["relics"] = serializeRelics(gc.relics);
    ev["potions"] = serializePotions(gc.potions, gc.potionCapacity);
}

int totalMonsterVitality(const BattleContext &bc) {
    int sum = 0;
    for (int i = 0; i < bc.monsters.monsterCount; ++i) {
        const auto &m = bc.monsters.arr[i];
        if (m.id != MonsterId::INVALID && !m.isDeadOrEscaped()) {
            sum += std::max(0, m.curHp) + std::max(0, m.block);
        }
    }
    return sum;
}

// ---------------------------------------------------------------------------
// Tracing Runner
// ---------------------------------------------------------------------------

enum class AgentKind {
    SIMPLE,
    MCTS
};

struct TraceRunner {
    AgentKind agentKind = AgentKind::SIMPLE;
    int mctsSims = 200;

    json maps = json::array();
    json events = json::array();

    int seq = 0;
    int totalTurns = 0;
    int totalCardsPlayed = 0;
    int recordedAct = 0;

    // Heuristic tables / pathing state
    fixed_list<int, 16> mapPath;
    int mapPathAct = -1;
    std::mt19937 rng;

    static constexpr int mapWeights[3][6] = {
        {100, 1000, 100, 10, 1, 0},
        {10, 1000, 10, 100, 1, 0},
        {100, 1000, 100, 1, 10, 0},
    };

    explicit TraceRunner(AgentKind kind, int sims, std::uint64_t seed)
        : agentKind(kind), mctsSims(sims), rng(static_cast<std::uint32_t>(seed ^ (seed >> 32))) {}

    void pushEvent(const GameContext &gc, json ev) {
        ev["seq"] = seq++;
        ev["act"] = gc.act;
        ev["floor"] = gc.floorNum;
        events.push_back(std::move(ev));
    }

    void checkNewAct(const GameContext &gc) {
        if (gc.act != recordedAct && gc.map != nullptr) {
            recordedAct = gc.act;
            maps.push_back(serializeMap(gc));
            int bossIdx = static_cast<int>(gc.boss);
            pushEvent(gc, json{
                {"type", "act_start"},
                {"boss", monsterEncounterEnumNames[bossIdx]},
                {"boss_name", monsterEncounterStrings[bossIdx]}
            });
        }
    }

    // ---- Combat helpers ----

    static int getHighHpMonster(const BattleContext &bc) {
        int bestHp = -1;
        int bestIdx = -1;
        for (int i = 0; i < bc.monsters.monsterCount; ++i) {
            if (bc.monsters.arr[i].isTargetable() && bc.monsters.arr[i].curHp > bestHp) {
                bestHp = bc.monsters.arr[i].curHp;
                bestIdx = i;
            }
        }
        return bestIdx;
    }

    static int getLowHpMonster(const BattleContext &bc) {
        int bestHp = 100000;
        int bestIdx = -1;
        for (int i = 0; i < bc.monsters.monsterCount; ++i) {
            if (bc.monsters.arr[i].isTargetable() && bc.monsters.arr[i].curHp < bestHp) {
                bestHp = bc.monsters.arr[i].curHp;
                bestIdx = i;
            }
        }
        return bestIdx;
    }

    static int getIncomingDamage(const BattleContext &bc, int act) {
        int incoming = 0;
        for (int i = 0; i < bc.monsters.monsterCount; ++i) {
            const auto &m = bc.monsters.arr[i];
            if (m.isDeadOrEscaped() || m.isHalfDead()) continue;
            if (bc.player.hasRelic<R::RUNIC_DOME>()) {
                incoming += 5 * act;
            } else if (isMoveAttack(m.moveHistory[0])) {
                DamageInfo d = m.getMoveBaseDamage(bc);
                incoming += m.calculateDamageToPlayer(bc, d.damage) * d.attackCount;
            }
        }
        return incoming;
    }

    static bool isAoeCardId(CardId id) {
        switch (id) {
            case CardId::CLEAVE:
            case CardId::IMMOLATE:
            case CardId::REAPER:
            case CardId::THUNDERCLAP:
            case CardId::WHIRLWIND:
            case CardId::SHOCKWAVE:
            case CardId::INTIMIDATE:
            case CardId::DRAMATIC_ENTRANCE:
            case CardId::THE_BOMB:
                return true;
            default:
                return false;
        }
    }

    static bool isDefensiveCardId(CardId id) {
        switch (id) {
            case CardId::DEFEND_RED:
            case CardId::GHOSTLY_ARMOR:
            case CardId::SHRUG_IT_OFF:
            case CardId::FLAME_BARRIER:
            case CardId::IMPERVIOUS:
            case CardId::TRUE_GRIT:
            case CardId::ARMAMENTS:
            case CardId::POWER_THROUGH:
            case CardId::SECOND_WIND:
            case CardId::ENTRENCH:
            case CardId::SENTINEL:
            case CardId::GOOD_INSTINCTS:
            case CardId::PANIC_BUTTON:
            case CardId::DARK_SHACKLES:
            case CardId::DISARM:
                return true;
            default:
                return false;
        }
    }

    search::Action pickSimpleBattleCardSelect(const BattleContext &bc) {
        auto valid = search::Action::enumerateCardSelectActions(bc);
        if (valid.empty()) {
            return search::Action(search::ActionType::MULTI_CARD_SELECT, 0);
        }
        if (valid.size() == 1) {
            return valid[0];
        }
        // Score single-card-select actions using Expert::getObtainWeight
        bool wantWorst = (bc.cardSelectInfo.cardSelectTask == CardSelectTask::EXHAUST_ONE ||
                          bc.cardSelectInfo.cardSelectTask == CardSelectTask::RECYCLE);
        int bestIdx = 0;
        int bestScore = wantWorst ? std::numeric_limits<int>::max() : std::numeric_limits<int>::min();
        for (int i = 0; i < static_cast<int>(valid.size()); ++i) {
            int sIdx = valid[i].getSelectIdx();
            CardId cid = CardId::INVALID;
            bool upg = false;
            switch (bc.cardSelectInfo.cardSelectTask) {
                case CardSelectTask::ARMAMENTS:
                case CardSelectTask::DUAL_WIELD:
                case CardSelectTask::EXHAUST_ONE:
                case CardSelectTask::FORETHOUGHT:
                case CardSelectTask::WARCRY:
                    if (sIdx >= 0 && sIdx < bc.cards.cardsInHand) {
                        cid = bc.cards.hand[sIdx].getId();
                        upg = bc.cards.hand[sIdx].isUpgraded();
                    }
                    break;
                case CardSelectTask::HEADBUTT:
                case CardSelectTask::LIQUID_MEMORIES_POTION:
                case CardSelectTask::HOLOGRAM:
                    if (sIdx >= 0 && sIdx < static_cast<int>(bc.cards.discardPile.size())) {
                        cid = bc.cards.discardPile[sIdx].getId();
                        upg = bc.cards.discardPile[sIdx].isUpgraded();
                    }
                    break;
                case CardSelectTask::EXHUME:
                    if (sIdx >= 0 && sIdx < static_cast<int>(bc.cards.exhaustPile.size())) {
                        cid = bc.cards.exhaustPile[sIdx].getId();
                        upg = bc.cards.exhaustPile[sIdx].isUpgraded();
                    }
                    break;
                case CardSelectTask::CODEX:
                case CardSelectTask::DISCOVERY:
                    if (sIdx >= 0 && sIdx < 3) {
                        cid = bc.cardSelectInfo.cards[sIdx];
                    }
                    break;
                case CardSelectTask::SECRET_TECHNIQUE:
                case CardSelectTask::SECRET_WEAPON:
                    if (sIdx >= 0 && sIdx < static_cast<int>(bc.cards.drawPile.size())) {
                        cid = bc.cards.drawPile[sIdx].getId();
                        upg = bc.cards.drawPile[sIdx].isUpgraded();
                    }
                    break;
                default:
                    break;
            }
            int score = (cid == CardId::INVALID) ? -100 : search::Expert::getObtainWeight(cid, upg);
            if ((!wantWorst && score > bestScore) || (wantWorst && score < bestScore)) {
                bestScore = score;
                bestIdx = i;
            }
        }
        return valid[bestIdx];
    }

    search::Action pickSimpleBattleAction(const BattleContext &bc, const GameContext &gc, bool &usedPotions) {
        if (bc.inputState == InputState::CARD_SELECT) {
            return pickSimpleBattleCardSelect(bc);
        }

        // Use potions on bosses, elites, or when HP is threatened
        int incoming = getIncomingDamage(bc, gc.act);
        bool wantPotion = !usedPotions && (isBossEncounter(bc.encounter) ||
                                           gc.curRoom == Room::ELITE ||
                                           incoming >= bc.player.curHp / 2);
        if (wantPotion) {
            for (int i = 0; i < std::min(bc.potionCapacity, 5); ++i) {
                Potion p = bc.potions[i];
                int pInt = static_cast<int>(p);
                if (pInt < static_cast<int>(Potion::AMBROSIA) || pInt > static_cast<int>(Potion::WEAK_POTION)) {
                    continue;
                }
                if (p == Potion::FAIRY_POTION || p == Potion::STANCE_POTION ||
                    p == Potion::SMOKE_BOMB || p == Potion::POISON_POTION) {
                    continue;
                }
                int target = 0;
                if (potionRequiresTarget(p)) {
                    if (bc.monsters.getTargetableCount() <= 0) continue;
                    target = getHighHpMonster(bc);
                    if (target < 0) continue;
                }
                search::Action pa(search::ActionType::POTION, i, target);
                if (pa.isValidAction(bc)) {
                    return pa;
                }
            }
            usedPotions = true;
        }

        if (!bc.isCardPlayAllowed() || bc.player.cardsPlayedThisTurn > 80) {
            return search::Action(search::ActionType::END_TURN);
        }

        fixed_list<int, 10> playable;
        for (int i = 0; i < bc.cards.cardsInHand; ++i) {
            if (bc.cards.hand[i].canUseOnAnyTarget(bc)) {
                playable.push_back(i);
            }
        }
        if (playable.empty()) {
            return search::Action(search::ActionType::END_TURN);
        }

        fixed_list<int, 10> zeroNonAtk, zeroAtk, paid, aoe;
        for (int idx : playable) {
            const auto &c = bc.cards.hand[idx];
            if (isAoeCardId(c.getId())) aoe.push_back(idx);
            if (c.cost == 0 || c.costForTurn == 0 || c.isFreeToPlay(bc)) {
                if (c.getType() == CardType::ATTACK) zeroAtk.push_back(idx);
                else zeroNonAtk.push_back(idx);
            } else {
                paid.push_back(idx);
            }
        }

        if (bc.player.block >= incoming && !paid.empty()) {
            fixed_list<int, 10> offensive;
            for (int idx : paid) {
                if (!isDefensiveCardId(bc.cards.hand[idx].getId())) {
                    offensive.push_back(idx);
                }
            }
            if (!offensive.empty()) {
                paid = offensive;
            }
        }

        auto pickBestFrom = [&](const fixed_list<int, 10> &list) {
            int bestIdx = list[0];
            int bestOrder = 100000;
            for (int idx : list) {
                const auto &c = bc.cards.hand[idx];
                int ord = 2 * search::Expert::getPlayOrdering(c.getId()) + (c.isUpgraded() ? -1 : 0);
                if (ord < bestOrder) {
                    bestOrder = ord;
                    bestIdx = idx;
                }
            }
            return bestIdx;
        };

        int bestCardIdx = playable[0];
        if (!zeroNonAtk.empty()) {
            bestCardIdx = pickBestFrom(zeroNonAtk);
        } else if (!paid.empty()) {
            bestCardIdx = pickBestFrom(paid);
            if (!aoe.empty() && bc.monsters.monstersAlive > 1 &&
                bc.cards.hand[bestCardIdx].getType() == CardType::ATTACK) {
                bestCardIdx = pickBestFrom(aoe);
            }
        } else if (!zeroAtk.empty()) {
            bestCardIdx = pickBestFrom(zeroAtk);
        } else {
            return search::Action(search::ActionType::END_TURN);
        }

        const auto &c = bc.cards.hand[bestCardIdx];
        if (!c.requiresTarget()) {
            search::Action ca(search::ActionType::CARD, bestCardIdx);
            if (ca.isValidAction(bc)) return ca;
        } else {
            int target = (c.getType() == CardType::ATTACK) ? getLowHpMonster(bc) : getHighHpMonster(bc);
            if (target < 0) target = bc.monsters.getFirstTargetable();
            if (target >= 0) {
                search::Action ca(search::ActionType::CARD, bestCardIdx, target);
                if (ca.isValidAction(bc)) return ca;
            }
        }
        return search::Action(search::ActionType::END_TURN);
    }

    // Faithful replication of BattleContext::executeActions() that intercepts
    // each individual monster turn and invokes `onBeforeMonsterPhase` so player
    // card_play events are always emitted before any forced monster turns (e.g. Time Eater).
    void executeBattleActions(
        BattleContext &bc,
        const GameContext &gc,
        const std::function<void()> &onBeforeMonsterPhase = nullptr)
    {
        g_debug_bc = &bc;
        bool playerPhaseCallbackFired = false;

        auto firePlayerCallbackIfNeeded = [&]() {
            if (!playerPhaseCallbackFired && onBeforeMonsterPhase) {
                playerPhaseCallbackFired = true;
                onBeforeMonsterPhase();
            }
        };

        while (true) {
            if (++bc.loopCount > 250000 || bc.monsters.monstersAlive < 0 || bc.turn > 200) {
                bc.outcome = Outcome::PLAYER_LOSS;
                break;
            }

            if (bc.inputState != InputState::EXECUTING_ACTIONS) {
                break;
            }

            if (bc.outcome == Outcome::PLAYER_LOSS) {
                break;
            }

            if (!bc.actionQueue.isEmpty()) {
                auto a = std::move(bc.actionQueue.popFront());
                a(bc);
                continue;
            }

            if (bc.outcome != Outcome::UNDECIDED) {
                break;
            }

            if (!bc.cardQueue.isEmpty()) {
                auto item = bc.cardQueue.popFront();
                if (item.isEndTurn) {
                    firePlayerCallbackIfNeeded();
                }
                bc.playCardQueueItem(item);
                continue;
            }

            // Can't-win check (same as BattleContext::executeActions)
            if (bc.cards.cardsInHand + bc.cards.discardPile.size() + bc.cards.drawPile.size() == 0) {
                bool hasDamageWithoutCards =
                    bc.player.hasStatus<PS::OMEGA>() ||
                    bc.player.hasStatus<PS::THORNS>() ||
                    bc.player.bomb1 || bc.player.bomb2 || bc.player.bomb3;
                if (!hasDamageWithoutCards && bc.monsters.arr[0].id != MonsterId::TRANSIENT) {
                    bc.outcome = Outcome::PLAYER_LOSS;
                    break;
                }
            }

            if (bc.outcome != Outcome::UNDECIDED) {
                break;
            }

            if (bc.monsterTurnIdx < bc.monsters.monsterCount) {
                firePlayerCallbackIfNeeded();

                int mIdx = bc.monsterTurnIdx;
                const auto &m = bc.monsters.arr[mIdx];
                bool willAct = (m.id != MonsterId::INVALID) &&
                               (!m.isDeadOrEscaped() || m.isHalfDead()) &&
                               !bc.monsters.skipTurn[mIdx];

                MonsterId mId = m.id;
                std::string mName = getPrettyMonsterName(mId);
                MMID moveId = m.moveHistory[0];
                std::string intentStr = getMonsterIntentString(moveId);
                std::string moveName = getPrettyMoveName(mId, moveId);
                int hpBefore = bc.player.curHp;
                int blockBefore = bc.player.block;
                int turnNum = bc.turn + 1;

                bc.monsters.doMonsterTurn(bc);

                // Drain actions queued by THIS monster's turn immediately
                while (bc.inputState == InputState::EXECUTING_ACTIONS &&
                       bc.outcome == Outcome::UNDECIDED &&
                       !bc.actionQueue.isEmpty()) {
                    if (++bc.loopCount > 250000) {
                        bc.outcome = Outcome::PLAYER_LOSS;
                        break;
                    }
                    auto a = std::move(bc.actionQueue.popFront());
                    a(bc);
                }

                if (willAct) {
                    int dmgToPlayer = std::max(0, hpBefore - bc.player.curHp);
                    int blockedDmg = 0;
                    if (isMoveAttack(moveId) || dmgToPlayer > 0 || moveId == MMID::EXPLODER_EXPLODE) {
                        blockedDmg = std::max(0, blockBefore - bc.player.block);
                    }
                    pushEvent(gc, json{
                        {"type", "monster_turn"},
                        {"turn", turnNum},
                        {"monster_idx", mIdx},
                        {"monster_id", monsterIdStrings[static_cast<int>(mId)]},
                        {"monster_name", mName},
                        {"move_id", monsterMoveStrings[static_cast<int>(moveId)]},
                        {"move_name", moveName},
                        {"intent", intentStr},
                        {"dmg_to_player", dmgToPlayer},
                        {"blocked_dmg", blockedDmg},
                        {"player", serializeCombatPlayer(bc, gc)},
                        {"monsters", serializeMonsters(bc)}
                    });
                }
                continue;
            }
            bc.monsters.skipTurn.reset();

            if (bc.outcome != Outcome::UNDECIDED) {
                break;
            }

            if (bc.turnHasEnded) {
                firePlayerCallbackIfNeeded();
                bc.afterMonsterTurns();
                continue;
            }

            if (bc.endTurnQueued) {
                firePlayerCallbackIfNeeded();
                bc.endTurnQueued = false;
                bc.onTurnEnding();
                continue;
            }

            if (bc.player.hasRelic<R::UNCEASING_TOP>()) {
                if (bc.cards.cardsInHand == 0) {
                    bc.drawCards(1);
                }
            }

            bc.setState(InputState::PLAYER_NORMAL);
            break;
        }

        if (bc.inputState != InputState::CARD_SELECT) {
            firePlayerCallbackIfNeeded();
        }
    }

    void applySingleCardSelect(BattleContext &bc, search::Action a) {
        const int idx = a.getSelectIdx();
        switch (bc.cardSelectInfo.cardSelectTask) {
            case CardSelectTask::ARMAMENTS:
                bc.chooseArmamentsCard(idx);
                break;
            case CardSelectTask::CODEX:
                if (idx != 3) bc.chooseCodexCard(bc.cardSelectInfo.codexCards()[idx]);
                break;
            case CardSelectTask::DISCOVERY:
                bc.chooseDiscoveryCard(bc.cardSelectInfo.discovery_Cards()[idx]);
                break;
            case CardSelectTask::DUAL_WIELD:
                bc.chooseDualWieldCard(idx);
                break;
            case CardSelectTask::EXHAUST_ONE:
                bc.chooseExhaustOneCard(idx);
                break;
            case CardSelectTask::EXHUME:
                bc.chooseExhumeCard(idx);
                break;
            case CardSelectTask::FORETHOUGHT:
                bc.chooseForethoughtCard(idx);
                break;
            case CardSelectTask::HEADBUTT:
                bc.chooseHeadbuttCard(idx);
                break;
            case CardSelectTask::HOLOGRAM:
                bc.chooseDiscardToHandCard(idx, false);
                break;
            case CardSelectTask::LIQUID_MEMORIES_POTION:
                bc.chooseDiscardToHandCard(idx, true);
                break;
            case CardSelectTask::SECRET_TECHNIQUE:
            case CardSelectTask::SECRET_WEAPON:
                bc.chooseDrawToHandCards(&idx, 1);
                break;
            case CardSelectTask::WARCRY:
                bc.chooseWarcryCard(idx);
                break;
            default:
                break;
        }
    }

    void applyMultiCardSelect(BattleContext &bc, search::Action a) {
        switch (bc.cardSelectInfo.cardSelectTask) {
            case CardSelectTask::EXHAUST_MANY:
                bc.chooseExhaustCards(a.getSelectedIdxs());
                break;
            case CardSelectTask::GAMBLE:
                bc.chooseGambleCards(a.getSelectedIdxs());
                break;
            default:
                break;
        }
    }

    void executeTracedBattleAction(BattleContext &bc, const GameContext &gc, search::Action a) {
        if (!a.isValidAction(bc)) {
            if (bc.inputState == InputState::CARD_SELECT) {
                a = pickSimpleBattleCardSelect(bc);
            } else {
                a = search::Action(search::ActionType::END_TURN);
            }
        }

        switch (a.getActionType()) {
            case search::ActionType::CARD: {
                int handIdx = a.getSourceIdx();
                const auto &c = bc.cards.hand[handIdx];
                json cardJson = serializeCardInstance(c, bc);
                int targetIdx = c.requiresTarget() ? a.getTargetIdx() : -1;
                int turnNum = bc.turn + 1;
                int hpBefore = bc.player.curHp;
                int blockBefore = bc.player.block;
                int monsterVitBefore = totalMonsterVitality(bc);

                const CardQueueItem item(c, a.getTargetIdx(), bc.player.energy);
                bc.addToBotCard(item);
                bc.inputState = InputState::EXECUTING_ACTIONS;

                bool emitted = false;
                auto emitCardPlay = [&]() {
                    if (emitted) return;
                    emitted = true;
                    ++totalCardsPlayed;
                    int dmgDealt = std::max(0, monsterVitBefore - totalMonsterVitality(bc));
                    int blockGained = std::max(0, bc.player.block - blockBefore);
                    int hpDelta = bc.player.curHp - hpBefore;
                    pushEvent(gc, json{
                        {"type", "card_play"},
                        {"turn", turnNum},
                        {"card", cardJson},
                        {"hand_idx", handIdx},
                        {"target_idx", targetIdx},
                        {"dmg_dealt", dmgDealt},
                        {"block_gained", blockGained},
                        {"hp_delta", hpDelta},
                        {"player", serializeCombatPlayer(bc, gc)},
                        {"monsters", serializeMonsters(bc)}
                    });
                };

                executeBattleActions(bc, gc, emitCardPlay);
                // If card opened a CARD_SELECT (Armaments/Headbutt/True Grit/etc.), finish it right away
                int guard = 0;
                while (bc.outcome == Outcome::UNDECIDED && bc.inputState == InputState::CARD_SELECT && ++guard < 8) {
                    search::Action sel = pickSimpleBattleCardSelect(bc);
                    if (sel.getActionType() == search::ActionType::SINGLE_CARD_SELECT) {
                        applySingleCardSelect(bc, sel);
                    } else {
                        applyMultiCardSelect(bc, sel);
                    }
                    bc.inputState = InputState::EXECUTING_ACTIONS;
                    executeBattleActions(bc, gc);
                }
                emitCardPlay();
                break;
            }

            case search::ActionType::POTION: {
                int slotIdx = a.getSourceIdx();
                Potion p = bc.potions[slotIdx];
                if (a.getTargetIdx() > 5) {
                    bc.discardPotion(slotIdx);
                    bc.inputState = InputState::EXECUTING_ACTIONS;
                    executeBattleActions(bc, gc);
                    break;
                }
                int targetIdx = potionRequiresTarget(p) ? a.getTargetIdx() : -1;
                int turnNum = bc.turn + 1;
                int hpBefore = bc.player.curHp;
                int blockBefore = bc.player.block;
                int monsterVitBefore = totalMonsterVitality(bc);

                bc.drinkPotion(slotIdx, a.getTargetIdx());
                bc.inputState = InputState::EXECUTING_ACTIONS;

                bool emitted = false;
                auto emitPotion = [&]() {
                    if (emitted) return;
                    emitted = true;
                    int dmgDealt = std::max(0, monsterVitBefore - totalMonsterVitality(bc));
                    int blockGained = std::max(0, bc.player.block - blockBefore);
                    int hpDelta = bc.player.curHp - hpBefore;
                    pushEvent(gc, json{
                        {"type", "potion_use"},
                        {"turn", turnNum},
                        {"potion_id", potionEnumNames[static_cast<int>(p)]},
                        {"potion_name", potionNames[static_cast<int>(p)]},
                        {"target_idx", targetIdx},
                        {"dmg_dealt", dmgDealt},
                        {"block_gained", blockGained},
                        {"hp_delta", hpDelta},
                        {"player", serializeCombatPlayer(bc, gc)},
                        {"monsters", serializeMonsters(bc)}
                    });
                };

                executeBattleActions(bc, gc, emitPotion);
                int guard = 0;
                while (bc.outcome == Outcome::UNDECIDED && bc.inputState == InputState::CARD_SELECT && ++guard < 8) {
                    search::Action sel = pickSimpleBattleCardSelect(bc);
                    if (sel.getActionType() == search::ActionType::SINGLE_CARD_SELECT) {
                        applySingleCardSelect(bc, sel);
                    } else {
                        applyMultiCardSelect(bc, sel);
                    }
                    bc.inputState = InputState::EXECUTING_ACTIONS;
                    executeBattleActions(bc, gc);
                }
                emitPotion();
                break;
            }

            case search::ActionType::SINGLE_CARD_SELECT: {
                applySingleCardSelect(bc, a);
                bc.inputState = InputState::EXECUTING_ACTIONS;
                executeBattleActions(bc, gc);
                break;
            }

            case search::ActionType::MULTI_CARD_SELECT: {
                applyMultiCardSelect(bc, a);
                bc.inputState = InputState::EXECUTING_ACTIONS;
                executeBattleActions(bc, gc);
                break;
            }

            case search::ActionType::END_TURN:
            default: {
                bc.endTurn();
                bc.inputState = InputState::EXECUTING_ACTIONS;
                executeBattleActions(bc, gc);
                break;
            }
        }
    }

    void runBattle(GameContext &gc) {
        BattleContext bc;
        bc.player.cc = gc.cc;
        bc.init(gc);
        bc.player.cc = gc.cc;

        // Resolve any turn-0 card select (e.g. Gambling Chip) before battle_start
        int initGuard = 0;
        while (bc.outcome == Outcome::UNDECIDED && bc.inputState == InputState::CARD_SELECT && ++initGuard < 8) {
            search::Action sel = pickSimpleBattleCardSelect(bc);
            if (sel.getActionType() == search::ActionType::SINGLE_CARD_SELECT) {
                applySingleCardSelect(bc, sel);
            } else {
                applyMultiCardSelect(bc, sel);
            }
            bc.inputState = InputState::EXECUTING_ACTIONS;
            executeBattleActions(bc, gc);
        }

        int encIdx = static_cast<int>(bc.encounter);
        bool isBurning = (gc.map != nullptr &&
                          gc.map->burningEliteX == gc.curMapNodeX &&
                          gc.map->burningEliteY == gc.curMapNodeY &&
                          gc.curRoom == Room::ELITE);

        pushEvent(gc, json{
            {"type", "battle_start"},
            {"room", roomStrings[static_cast<int>(gc.curRoom)]},
            {"encounter", monsterEncounterEnumNames[encIdx]},
            {"encounter_name", monsterEncounterStrings[encIdx]},
            {"is_burning_elite", isBurning},
            {"player", serializeCombatPlayer(bc, gc)},
            {"monsters", serializeMonsters(bc)}
        });

        int lastTurnEmitted = -1;
        auto emitTurnStartIfNeeded = [&]() {
            if (bc.outcome == Outcome::UNDECIDED && bc.turn > lastTurnEmitted) {
                lastTurnEmitted = bc.turn;
                ++totalTurns;
                json playerSnap = serializeCombatPlayer(bc, gc);
                pushEvent(gc, json{
                    {"type", "turn_start"},
                    {"turn", bc.turn + 1},
                    {"player", playerSnap},
                    {"draw_count", static_cast<int>(bc.cards.drawPile.size())},
                    {"discard_count", static_cast<int>(bc.cards.discardPile.size())},
                    {"exhaust_count", static_cast<int>(bc.cards.exhaustPile.size())},
                    {"monsters", serializeMonsters(bc)}
                });
            }
        };

        emitTurnStartIfNeeded();

        if (agentKind == AgentKind::SIMPLE) {
            bool usedPotions = false;
            int stepGuard = 0;
            while (bc.outcome == Outcome::UNDECIDED && ++stepGuard < 4000) {
                emitTurnStartIfNeeded();
                search::Action a = pickSimpleBattleAction(bc, gc, usedPotions);
                executeTracedBattleAction(bc, gc, a);
            }
            if (bc.outcome == Outcome::UNDECIDED) {
                bc.outcome = Outcome::PLAYER_LOSS;
            }
        } else {
            // MCTS via BattleScumSearcher2
            std::vector<search::Action> planned;
            int bestOutcomeHp = -1;
            int stepGuard = 0;
            int simsForBattle = isBossEncounter(bc.encounter) ? (mctsSims * 2) : mctsSims;

            while (bc.outcome == Outcome::UNDECIDED && ++stepGuard < 4000) {
                emitTurnStartIfNeeded();

                if (bc.inputState == InputState::CARD_SELECT) {
                    search::Action sel = pickSimpleBattleCardSelect(bc);
                    executeTracedBattleAction(bc, gc, sel);
                    planned.clear();
                    bestOutcomeHp = -1;
                    continue;
                }

                // If we have a valid planned winning action, execute up to 6 steps before re-checking
                if (!planned.empty() && planned.back().isValidAction(bc)) {
                    search::Action a = planned.back();
                    planned.pop_back();
                    executeTracedBattleAction(bc, gc, a);
                    continue;
                }
                planned.clear();
                bestOutcomeHp = -1;

                search::BattleScumSearcher2 searcher(bc);
                searcher.search(simsForBattle);

                if (searcher.outcomePlayerHp > bestOutcomeHp && !searcher.bestActionSequence.empty()) {
                    planned.assign(searcher.bestActionSequence.rbegin(), searcher.bestActionSequence.rend());
                    bestOutcomeHp = searcher.outcomePlayerHp;
                }

                if (!planned.empty() && planned.back().isValidAction(bc)) {
                    int stepsToRun = std::min<int>(8, static_cast<int>(planned.size()));
                    for (int s = 0; s < stepsToRun && bc.outcome == Outcome::UNDECIDED && !planned.empty(); ++s) {
                        emitTurnStartIfNeeded();
                        search::Action a = planned.back();
                        planned.pop_back();
                        if (!a.isValidAction(bc)) break;
                        executeTracedBattleAction(bc, gc, a);
                    }
                } else {
                    // Pick highest-visit edge from MCTS root
                    const search::BattleScumSearcher2::Edge *bestEdge = nullptr;
                    std::int64_t bestVisits = -1;
                    for (const auto &edge : searcher.root.edges) {
                        if (edge.node.simulationCount > bestVisits && edge.action.isValidAction(bc)) {
                            bestVisits = edge.node.simulationCount;
                            bestEdge = &edge;
                        }
                    }
                    if (bestEdge != nullptr) {
                        executeTracedBattleAction(bc, gc, bestEdge->action);
                    } else {
                        bool dummy = true;
                        search::Action fallback = pickSimpleBattleAction(bc, gc, dummy);
                        executeTracedBattleAction(bc, gc, fallback);
                    }
                }
            }
            if (bc.outcome == Outcome::UNDECIDED) {
                bc.outcome = Outcome::PLAYER_LOSS;
            }
        }

        int battleTurns = std::max(1, bc.turn + 1);
        std::string battleOutcome = (bc.outcome == Outcome::PLAYER_VICTORY) ? "VICTORY" : "DEFEAT";
        Room battleRoom = gc.curRoom;
        bc.exitBattle(gc);

        json endEv = json{
            {"type", "battle_end"},
            {"room", roomStrings[static_cast<int>(battleRoom)]},
            {"encounter", monsterEncounterEnumNames[encIdx]},
            {"encounter_name", monsterEncounterStrings[encIdx]},
            {"outcome", battleOutcome},
            {"turns", battleTurns}
        };
        attachGameSnapshot(endEv, gc);
        pushEvent(gc, std::move(endEv));
    }

    // ---- Out-of-combat helpers ----

    Card pickAndResolveCardSelect(GameContext &gc, json &offeredOut) {
        offeredOut = json::array();
        if (gc.screenState != ScreenState::CARD_SELECT || gc.info.toSelectCards.empty()) {
            return Card();
        }
        int n = gc.info.toSelectCards.size();
        for (int i = 0; i < n; ++i) {
            offeredOut.push_back(serializeCard(gc.info.toSelectCards[i].card));
        }

        bool wantHigh = (gc.info.selectScreenType == CardSelectScreenType::UPGRADE ||
                         gc.info.selectScreenType == CardSelectScreenType::DUPLICATE ||
                         gc.info.selectScreenType == CardSelectScreenType::OBTAIN ||
                         gc.info.selectScreenType == CardSelectScreenType::BOTTLE);

        int bestIdx = 0;
        int bestScore = wantHigh ? std::numeric_limits<int>::min() : std::numeric_limits<int>::max();
        for (int i = 0; i < n; ++i) {
            const Card &c = gc.info.toSelectCards[i].card;
            int w = search::Expert::getObtainWeight(c.getId(), c.isUpgraded());
            if (!wantHigh && c.getType() == CardType::CURSE) {
                w -= 10000;
            }
            if ((wantHigh && w > bestScore) || (!wantHigh && w < bestScore)) {
                bestScore = w;
                bestIdx = i;
            }
        }

        Card chosen = gc.info.toSelectCards[bestIdx].card;
        if (gc.info.selectScreenType == CardSelectScreenType::UPGRADE && chosen.canUpgrade()) {
            chosen.upgrade();
        }
        search::GameAction(bestIdx).execute(gc);
        return chosen;
    }

    std::vector<Card> drainCardSelect(GameContext &gc, json &offeredOut) {
        std::vector<Card> picked;
        int guard = 0;
        while (gc.outcome == GameOutcome::UNDECIDED && gc.screenState == ScreenState::CARD_SELECT && ++guard < 8) {
            json stepOffered;
            Card c = pickAndResolveCardSelect(gc, stepOffered);
            if (offeredOut.empty()) {
                offeredOut = stepOffered;
            }
            if (c.id != CardId::INVALID) {
                picked.push_back(c);
            }
        }
        return picked;
    }

    int pickBestCardFromReward(const GameContext &gc, const CardReward &reward) {
        if (reward.empty()) return -1;
        // Count copies already in deck
        std::unordered_map<int, int> counts;
        for (int i = 0; i < gc.deck.size(); ++i) {
            counts[static_cast<int>(gc.deck.cards[i].id)]++;
        }

        int bestIdx = -1;
        double bestScore = -1e9;
        for (int i = 0; i < reward.size(); ++i) {
            const Card &c = reward[i];
            double score = search::Expert::getObtainWeight(c.getId(), c.isUpgraded());
            if (gc.act == 1 && c.getType() == CardType::ATTACK) {
                score *= 1.25;
            }
            int copies = counts[static_cast<int>(c.id)];
            if (copies >= 2) {
                score *= 0.65;
            }
            if (score > bestScore) {
                bestScore = score;
                bestIdx = i;
            }
        }

        // Skip weak cards if deck is already sizeable
        double skipThreshold = (gc.deck.size() >= 22) ? 65.0 : (gc.deck.size() >= 15 ? 45.0 : 25.0);
        if (bestScore < skipThreshold) {
            return -1; // skip
        }
        return bestIdx;
    }

    void handleMapScreen(GameContext &gc) {
        checkNewAct(gc);

        int nextX = 0;
        if (gc.act == 4) {
            nextX = 3;
        } else if (gc.curMapNodeY == 14) {
            nextX = 0; // Boss room
        } else {
            if (gc.curMapNodeY < 0 || mapPathAct != gc.act) {
                mapPath = search::SimpleAgent::getBestMapPathForWeights(*gc.map, mapWeights[std::clamp(gc.act - 1, 0, 2)]);
                mapPathAct = gc.act;
            }
            int idx = gc.curMapNodeY + 1;
            if (idx >= 0 && idx < mapPath.size()) {
                nextX = mapPath[idx];
            }
        }

        search::GameAction actMove(nextX);
        if (!actMove.isValidAction(gc)) {
            auto all = search::GameAction::getAllActionsInState(gc);
            if (all.empty()) {
                gc.outcome = GameOutcome::PLAYER_LOSS;
                return;
            }
            actMove = all[0];
        }

        actMove.execute(gc);

        int outX = gc.curMapNodeX;
        int outY = gc.curMapNodeY;
        if (gc.curRoom == Room::BOSS && gc.act < 4) {
            outX = 3;
            outY = 15;
        }
        pushEvent(gc, json{
            {"type", "map_move"},
            {"x", outX},
            {"y", outY},
            {"room", roomStrings[static_cast<int>(gc.curRoom)]},
            {"hp", gc.curHp},
            {"max_hp", gc.maxHp},
            {"gold", gc.gold}
        });
    }

    void handleNeow(GameContext &gc) {
        json offeredOptions = json::array();
        for (int i = 0; i < 4; ++i) {
            offeredOptions.push_back(neowOptionText(gc.info.neowRewards[i]));
        }

        // Prefer option 0 or 1 (safe bonus with no downside)
        int choiceIdx = 0;
        if (gc.info.neowRewards[1].d == Neow::Drawback::NONE &&
            (gc.info.neowRewards[1].r == Neow::Bonus::HUNDRED_GOLD ||
             gc.info.neowRewards[1].r == Neow::Bonus::RANDOM_COMMON_RELIC ||
             gc.info.neowRewards[1].r == Neow::Bonus::THREE_ENEMY_KILL)) {
            choiceIdx = 1;
        }
        search::GameAction a(choiceIdx);
        if (!a.isValidAction(gc)) {
            auto all = search::GameAction::getAllActionsInState(gc);
            a = all.empty() ? search::GameAction(0) : all[0];
            choiceIdx = a.getIdx1();
        }

        std::string optText = offeredOptions[std::clamp(choiceIdx, 0, 3)].get<std::string>();
        int relicsBefore = gc.relics.size();
        a.execute(gc);

        json offeredCards = json::array();
        json offeredRelics = json::array();
        std::string pickedItem = optText;

        // Resolve immediate card select (Upgrade/Remove/Transform)
        if (gc.screenState == ScreenState::CARD_SELECT) {
            auto picked = drainCardSelect(gc, offeredCards);
            if (!picked.empty()) {
                std::string names;
                for (size_t i = 0; i < picked.size(); ++i) {
                    if (i > 0) names += ", ";
                    names += picked[i].getName();
                    if (picked[i].isUpgraded()) names += "+";
                }
                pickedItem = optText + " (" + names + ")";
            }
        }

        // Resolve immediate Neow card reward if opened
        if (gc.screenState == ScreenState::REWARDS && gc.floorNum == 0) {
            auto &r = gc.info.rewardsContainer;
            if (r.cardRewardCount > 0) {
                const auto &cr = r.cardRewards[0];
                for (int i = 0; i < cr.size(); ++i) {
                    offeredCards.push_back(serializeCard(cr[i]));
                }
                int cIdx = pickBestCardFromReward(gc, cr);
                if (cIdx >= 0 && cIdx < cr.size()) {
                    Card chosen = cr[cIdx];
                    search::GameAction(search::GameAction::RewardsActionType::CARD, 0, cIdx).execute(gc);
                    pickedItem = std::string(chosen.getName()) + (chosen.isUpgraded() ? "+" : "");
                } else {
                    search::GameAction(search::GameAction::RewardsActionType::CARD, 0, 5).execute(gc);
                    pickedItem = "Skipped Card";
                }
            }
            while (gc.screenState == ScreenState::REWARDS && gc.info.rewardsContainer.potionCount > 0 && gc.potionCount < gc.potionCapacity) {
                search::GameAction(search::GameAction::RewardsActionType::POTION, 0).execute(gc);
            }
            if (gc.screenState == ScreenState::REWARDS) {
                search::GameAction(search::GameAction::RewardsActionType::SKIP).execute(gc);
            }
        }

        for (int i = relicsBefore; i < gc.relics.size(); ++i) {
            offeredRelics.push_back(serializeRelicItem(gc.relics.relics[i].id, -1));
        }

        json ev = json{
            {"type", "neow"},
            {"title", "Neow's Blessing"},
            {"choice_text", optText},
            {"offered_options", offeredOptions},
            {"offered_cards", offeredCards},
            {"offered_relics", offeredRelics},
            {"picked_item", pickedItem}
        };
        attachGameSnapshot(ev, gc);
        pushEvent(gc, std::move(ev));
    }

    void handleEventScreen(GameContext &gc) {
        if (gc.curEvent == Event::NEOW) {
            handleNeow(gc);
            return;
        }

        Event evEnum = gc.curEvent;
        std::string evId = getEventEnumId(evEnum);
        std::string title = eventGameNames[static_cast<int>(evEnum)];
        int hpBefore = gc.curHp;
        int maxHpBefore = gc.maxHp;
        int goldBefore = gc.gold;
        int deckBefore = gc.deck.size();
        int relicsBefore = gc.relics.size();

        auto valid = search::GameAction::getAllActionsInState(gc);
        if (valid.empty()) {
            gc.regainControl();
            return;
        }

        // Smart safe event preferences (matching SimpleAgent where valid)
        int preferredIdx = -1;
        switch (evEnum) {
            case Event::THE_SSSSSERPENT:
            case Event::GHOSTS:
            case Event::GOLDEN_IDOL:
            case Event::MASKED_BANDITS:
            case Event::THE_LIBRARY:
                preferredIdx = 1;
                break;
            case Event::AUGMENTER:
            case Event::VAMPIRES:
                preferredIdx = 2;
                break;
            case Event::KNOWING_SKULL:
                preferredIdx = 3;
                break;
            case Event::BIG_FISH:
                preferredIdx = (gc.curHp < gc.maxHp - 15) ? 0 : 1;
                break;
            default:
                break;
        }

        search::GameAction chosen = valid[0];
        if (preferredIdx >= 0) {
            for (const auto &v : valid) {
                if (v.getIdx1() == preferredIdx) {
                    chosen = v;
                    break;
                }
            }
        }

        chosen.execute(gc);

        json offeredCards = json::array();
        json offeredRelics = json::array();
        std::string pickedStr = "Option " + std::to_string(chosen.getIdx1() + 1);

        if (gc.screenState == ScreenState::CARD_SELECT) {
            auto picked = drainCardSelect(gc, offeredCards);
            if (!picked.empty()) {
                pickedStr = std::string(picked[0].getName()) + (picked[0].isUpgraded() ? "+" : "");
            }
        }

        for (int i = relicsBefore; i < gc.relics.size(); ++i) {
            offeredRelics.push_back(serializeRelicItem(gc.relics.relics[i].id, -1));
        }

        // Build readable summary of what happened
        std::vector<std::string> effects;
        if (gc.curHp != hpBefore) {
            int d = gc.curHp - hpBefore;
            effects.push_back((d > 0 ? "HP +" : "HP ") + std::to_string(d));
        }
        if (gc.maxHp != maxHpBefore) {
            int d = gc.maxHp - maxHpBefore;
            effects.push_back((d > 0 ? "Max HP +" : "Max HP ") + std::to_string(d));
        }
        if (gc.gold != goldBefore) {
            int d = gc.gold - goldBefore;
            effects.push_back((d > 0 ? "Gold +" : "Gold ") + std::to_string(d));
        }
        if (gc.relics.size() > relicsBefore) {
            effects.push_back(std::string("Gained ") + relicNames[static_cast<int>(gc.relics.relics.back().id)]);
            pickedStr = relicNames[static_cast<int>(gc.relics.relics.back().id)];
        }
        if (gc.deck.size() > deckBefore) {
            const Card &newest = gc.deck.cards[gc.deck.size() - 1];
            std::string cname = std::string(newest.getName()) + (newest.isUpgraded() ? "+" : "");
            effects.push_back("Obtained " + cname);
            pickedStr = cname;
        } else if (gc.deck.size() < deckBefore) {
            effects.push_back("Removed a card");
        }
        if (gc.screenState == ScreenState::BATTLE) {
            effects.push_back("Entered combat!");
        }

        std::string choiceText = pickedStr;
        if (!effects.empty()) {
            choiceText += " (";
            for (size_t i = 0; i < effects.size(); ++i) {
                if (i > 0) choiceText += ", ";
                choiceText += effects[i];
            }
            choiceText += ")";
        }

        json ev = json{
            {"type", "event"},
            {"event_id", evId},
            {"title", title},
            {"choice_text", choiceText},
            {"offered_cards", offeredCards},
            {"offered_relics", offeredRelics},
            {"picked_item", pickedStr}
        };
        attachGameSnapshot(ev, gc);
        pushEvent(gc, std::move(ev));
    }

    void handleCampfire(GameContext &gc) {
        const bool canRest = !gc.hasRelic(RelicId::COFFEE_DRIPPER);
        const bool canSmith = !gc.relics.has(RelicId::FUSION_HAMMER) && gc.deck.getUpgradeableCount() > 0;
        const bool canLift = gc.relics.has(RelicId::GIRYA) && gc.relics.getRelicValue(RelicId::GIRYA) != 3;
        const bool canDig = gc.relics.has(RelicId::SHOVEL);
        const bool canRemove = gc.relics.has(RelicId::PEACE_PIPE) && gc.deck.getTransformableCount(1) > 0;
        const bool canRecall = !gc.hasKey(Key::RUBY_KEY);

        int idx = 6;
        std::string actionName = "SKIP";
        if (canRest && (gc.curHp < gc.maxHp * 0.55 ||
                        (gc.act != 1 && gc.floorNum % 17 == 15 && gc.curHp < gc.maxHp * 0.85))) {
            idx = 0; actionName = "REST";
        } else if (canSmith) {
            idx = 1; actionName = "SMITH";
        } else if (canLift) {
            idx = 3; actionName = "LIFT";
        } else if (canDig) {
            idx = 5; actionName = "DIG";
        } else if (canRemove) {
            idx = 4; actionName = "TOKE";
        } else if (canRest) {
            idx = 0; actionName = "REST";
        } else if (canRecall) {
            idx = 2; actionName = "RECALL";
        }

        search::GameAction a(idx);
        if (!a.isValidAction(gc)) {
            auto all = search::GameAction::getAllActionsInState(gc);
            a = all.empty() ? search::GameAction(6) : all[0];
            idx = a.getIdx1();
            static const char *names[] = {"REST", "SMITH", "RECALL", "LIFT", "TOKE", "DIG", "SKIP"};
            actionName = (idx >= 0 && idx <= 6) ? names[idx] : "SKIP";
        }

        int hpBefore = gc.curHp;
        a.execute(gc);

        json offeredCards = json::array();
        json pickedCard = nullptr;
        std::string pickedItem = actionName;
        std::string choiceText;

        if (gc.screenState == ScreenState::CARD_SELECT) {
            auto picked = drainCardSelect(gc, offeredCards);
            if (!picked.empty()) {
                pickedCard = serializeCard(picked[0]);
                pickedItem = std::string(picked[0].getName()) + (picked[0].isUpgraded() ? "+" : "");
            }
        }

        int hpDelta = gc.curHp - hpBefore;
        if (actionName == "REST") {
            choiceText = "Rested and healed +" + std::to_string(hpDelta) + " HP";
            pickedItem = "Heal +" + std::to_string(hpDelta) + " HP";
        } else if (actionName == "SMITH") {
            choiceText = "Smithed " + pickedItem;
        } else if (actionName == "RECALL") {
            choiceText = "Recalled Ruby Key";
            pickedItem = "Ruby Key";
        } else if (actionName == "LIFT") {
            choiceText = "Lifted weights (+1 Strength)";
            pickedItem = "+1 Strength";
        } else if (actionName == "TOKE") {
            choiceText = "Toked and removed " + pickedItem;
        } else if (actionName == "DIG") {
            choiceText = "Dug up a relic";
        } else {
            choiceText = "Left the campfire";
        }

        json ev = json{
            {"type", "campfire"},
            {"title", "Rest Site"},
            {"action", actionName},
            {"choice_text", choiceText},
            {"offered_cards", offeredCards},
            {"picked_item", pickedItem},
            {"picked_card", pickedCard},
            {"hp_delta", hpDelta}
        };
        attachGameSnapshot(ev, gc);
        pushEvent(gc, std::move(ev));
    }

    void handleTreasureRoom(GameContext &gc) {
        static const char *chestNames[] = {"SMALL", "MEDIUM", "LARGE"};
        static const char *chestPretty[] = {"Small", "Medium", "Large"};
        int cSizeIdx = std::clamp(static_cast<int>(gc.info.chestSize), 0, 2);

        bool openChest = true;
        if (gc.relics.has(RelicId::CURSED_KEY) && gc.info.chestSize != ChestSize::LARGE) {
            openChest = false;
        }

        json offeredRelics = json::array();
        std::string pickedItem = "Skipped Chest";
        std::string choiceText = "Skipped chest (Cursed Key)";

        if (openChest) {
            search::GameAction(0).execute(gc); // opens chest -> REWARDS
            int goldGained = 0;
            std::vector<std::string> items;

            int guard = 0;
            while (gc.outcome == GameOutcome::UNDECIDED && gc.screenState == ScreenState::REWARDS && ++guard < 16) {
                auto &r = gc.info.rewardsContainer;
                if (r.goldRewardCount > 0) {
                    goldGained += r.gold[0];
                    search::GameAction(search::GameAction::RewardsActionType::GOLD, 0).execute(gc);
                } else if (r.relicCount > 0) {
                    RelicId rid = r.relics[0];
                    offeredRelics.push_back(serializeRelicItem(rid, -1));
                    items.push_back(relicNames[static_cast<int>(rid)]);
                    search::GameAction(search::GameAction::RewardsActionType::RELIC, 0).execute(gc);
                    if (gc.screenState == ScreenState::CARD_SELECT) {
                        json dummy;
                        drainCardSelect(gc, dummy);
                    }
                } else {
                    search::GameAction(search::GameAction::RewardsActionType::SKIP).execute(gc);
                }
            }

            if (goldGained > 0) {
                items.push_back("+" + std::to_string(goldGained) + "g");
            }
            if (!items.empty()) {
                pickedItem = items[0];
                choiceText = std::string("Opened ") + chestPretty[cSizeIdx] + " Chest: ";
                for (size_t i = 0; i < items.size(); ++i) {
                    if (i > 0) choiceText += ", ";
                    choiceText += items[i];
                }
            } else {
                choiceText = std::string("Opened ") + chestPretty[cSizeIdx] + " Chest";
            }
        } else {
            search::GameAction(1).execute(gc);
        }

        json ev = json{
            {"type", "treasure"},
            {"title", "Treasure Chest"},
            {"chest_size", chestNames[cSizeIdx]},
            {"choice_text", choiceText},
            {"offered_relics", offeredRelics},
            {"picked_item", pickedItem}
        };
        attachGameSnapshot(ev, gc);
        pushEvent(gc, std::move(ev));
    }

    void handleRewardsScreen(GameContext &gc) {
        int goldGained = 0;
        json collectedRelics = json::array();
        json collectedPotions = json::array();
        bool emittedAny = false;

        int guard = 0;
        while (gc.outcome == GameOutcome::UNDECIDED && gc.screenState == ScreenState::REWARDS && ++guard < 32) {
            auto &r = gc.info.rewardsContainer;

            if (r.goldRewardCount > 0) {
                goldGained += r.gold[0];
                search::GameAction(search::GameAction::RewardsActionType::GOLD, 0).execute(gc);
                continue;
            }

            if (r.relicCount > 0) {
                RelicId rid = r.relics[0];
                collectedRelics.push_back(serializeRelicItem(rid, -1));
                search::GameAction(search::GameAction::RewardsActionType::RELIC, 0).execute(gc);
                if (gc.screenState == ScreenState::CARD_SELECT) {
                    json dummy;
                    drainCardSelect(gc, dummy);
                }
                continue;
            }

            if (r.potionCount > 0 && gc.potionCount < gc.potionCapacity) {
                Potion pid = r.potions[0];
                collectedPotions.push_back(json{
                    {"id", potionEnumNames[static_cast<int>(pid)]},
                    {"name", potionNames[static_cast<int>(pid)]},
                    {"slot", gc.potionCount}
                });
                search::GameAction(search::GameAction::RewardsActionType::POTION, 0).execute(gc);
                continue;
            }

            if (r.emeraldKey) {
                search::GameAction(search::GameAction::RewardsActionType::KEY).execute(gc);
                continue;
            }

            if (r.cardRewardCount > 0) {
                int rIdx = r.cardRewardCount - 1;
                CardReward cr = r.cardRewards[rIdx];
                json offeredCards = json::array();
                for (int i = 0; i < cr.size(); ++i) {
                    offeredCards.push_back(serializeCard(cr[i]));
                }

                int pickIdx = pickBestCardFromReward(gc, cr);
                json pickedCard = nullptr;
                std::string pickedItem = "Skip";
                bool skipped = true;

                if (pickIdx >= 0 && pickIdx < cr.size()) {
                    Card chosen = cr[pickIdx];
                    pickedCard = serializeCard(chosen);
                    pickedItem = std::string(chosen.getName()) + (chosen.isUpgraded() ? "+" : "");
                    skipped = false;
                    search::GameAction(search::GameAction::RewardsActionType::CARD, rIdx, pickIdx).execute(gc);
                } else {
                    search::GameAction(search::GameAction::RewardsActionType::CARD, rIdx, 5).execute(gc);
                }

                std::string choiceText = skipped ? "Skipped card reward" : ("Picked " + pickedItem);
                if (goldGained > 0) {
                    choiceText += " (+" + std::to_string(goldGained) + "g)";
                }

                json ev = json{
                    {"type", "card_reward"},
                    {"title", "Combat Rewards"},
                    {"choice_text", choiceText},
                    {"gold_gained", goldGained},
                    {"offered_cards", offeredCards},
                    {"offered_relics", collectedRelics},
                    {"offered_potions", collectedPotions},
                    {"picked_item", pickedItem},
                    {"picked_card", pickedCard},
                    {"skipped", skipped}
                };
                attachGameSnapshot(ev, gc);
                pushEvent(gc, std::move(ev));

                emittedAny = true;
                goldGained = 0;
                collectedRelics = json::array();
                collectedPotions = json::array();
                continue;
            }

            // Done with rewards
            search::GameAction(search::GameAction::RewardsActionType::SKIP).execute(gc);
            break;
        }

        if (!emittedAny && (goldGained > 0 || !collectedRelics.empty() || !collectedPotions.empty())) {
            std::string pickedItem = "Loot";
            std::string choiceText = "Collected rewards";
            if (!collectedRelics.empty()) {
                pickedItem = collectedRelics[0]["name"].get<std::string>();
                choiceText = "Collected " + pickedItem;
            } else if (goldGained > 0) {
                pickedItem = "+" + std::to_string(goldGained) + "g";
                choiceText = "Collected +" + std::to_string(goldGained) + " Gold";
            }
            json ev = json{
                {"type", "card_reward"},
                {"title", "Rewards"},
                {"choice_text", choiceText},
                {"gold_gained", goldGained},
                {"offered_cards", json::array()},
                {"offered_relics", collectedRelics},
                {"offered_potions", collectedPotions},
                {"picked_item", pickedItem},
                {"picked_card", nullptr},
                {"skipped", false}
            };
            attachGameSnapshot(ev, gc);
            pushEvent(gc, std::move(ev));
        }
    }

    void handleBossRelic(GameContext &gc) {
        json offeredRelics = json::array();
        int bestIdx = 0;
        int bestOrder = 100000;
        for (int i = 0; i < 3; ++i) {
            RelicId rid = gc.info.bossRelics[i];
            offeredRelics.push_back(serializeRelicItem(rid, -1));
            int ord = search::Expert::getBossRelicOrdering(rid);
            if (ord < bestOrder) {
                bestOrder = ord;
                bestIdx = i;
            }
        }

        RelicId chosenId = gc.info.bossRelics[bestIdx];
        json pickedRelic = serializeRelicItem(chosenId, -1);
        std::string pickedName = relicNames[static_cast<int>(chosenId)];

        int actBefore = gc.act;
        int floorBefore = gc.floorNum;
        search::GameAction(bestIdx).execute(gc);

        if (gc.screenState == ScreenState::CARD_SELECT) {
            json dummy;
            drainCardSelect(gc, dummy);
        }

        json ev = json{
            {"type", "boss_relic"},
            {"title", "Boss Chest"},
            {"choice_text", "Picked " + pickedName},
            {"offered_relics", offeredRelics},
            {"picked_item", pickedName},
            {"picked_relic", pickedRelic}
        };
        attachGameSnapshot(ev, gc);
        ev["seq"] = seq++;
        ev["act"] = actBefore;
        ev["floor"] = floorBefore;
        events.push_back(std::move(ev));
    }

    void handleShop(GameContext &gc) {
        auto snapshotShop = [&](json &cardsOut, json &relicsOut, json &potionsOut) {
            const auto &s = gc.info.shop;
            cardsOut = json::array();
            for (int i = 0; i < 7; ++i) {
                if (s.cardPrice(i) != -1 && s.cards[i].id != CardId::INVALID) {
                    json cj = serializeCard(s.cards[i]);
                    cj["price"] = s.cardPrice(i);
                    cardsOut.push_back(std::move(cj));
                }
            }
            relicsOut = json::array();
            for (int i = 0; i < 3; ++i) {
                if (s.relicPrice(i) != -1 && s.relics[i] != RelicId::INVALID) {
                    json rj = serializeRelicItem(s.relics[i], -1);
                    rj["price"] = s.relicPrice(i);
                    relicsOut.push_back(std::move(rj));
                }
            }
            potionsOut = json::array();
            for (int i = 0; i < 3; ++i) {
                if (s.potionPrice(i) != -1 && s.potions[i] != Potion::INVALID && s.potions[i] != Potion::EMPTY_POTION_SLOT) {
                    int pInt = static_cast<int>(s.potions[i]);
                    potionsOut.push_back(json{
                        {"id", potionEnumNames[pInt]},
                        {"name", potionNames[pInt]},
                        {"slot", i},
                        {"price", s.potionPrice(i)}
                    });
                }
            }
        };

        bool boughtAnything = false;
        int guard = 0;
        while (gc.outcome == GameOutcome::UNDECIDED && gc.screenState == ScreenState::SHOP_ROOM && ++guard < 16) {
            auto &s = gc.info.shop;
            json offeredCards, offeredRelics, offeredPotions;
            snapshotShop(offeredCards, offeredRelics, offeredPotions);
            int removeCost = s.removeCost;

            // 1) Remove a Curse or Strike if affordable
            if (s.removeCost != -1 && gc.gold >= s.removeCost && gc.deck.getTransformableCount(1) > 0) {
                int cost = s.removeCost;
                search::GameAction(search::GameAction::RewardsActionType::CARD_REMOVE).execute(gc);
                json dummy;
                auto removed = drainCardSelect(gc, dummy);
                std::string rName = removed.empty() ? "Card" : (std::string(removed[0].getName()) + (removed[0].isUpgraded() ? "+" : ""));
                json pickedCard = removed.empty() ? json(nullptr) : serializeCard(removed[0]);
                json ev = json{
                    {"type", "shop"},
                    {"title", "Merchant's Shop"},
                    {"choice_text", "Removed " + rName + " (" + std::to_string(cost) + "g)"},
                    {"offered_cards", offeredCards},
                    {"offered_relics", offeredRelics},
                    {"offered_potions", offeredPotions},
                    {"remove_cost", removeCost},
                    {"picked_item", "Remove " + rName},
                    {"picked_card", pickedCard},
                    {"gold_spent", cost}
                };
                attachGameSnapshot(ev, gc);
                pushEvent(gc, std::move(ev));
                boughtAnything = true;
                continue;
            }

            // 2) Buy strong affordable card
            int bestCardSlot = -1;
            int bestCardScore = 55; // minimum quality threshold
            for (int i = 0; i < 7; ++i) {
                if (s.cardPrice(i) != -1 && gc.gold >= s.cardPrice(i) && s.cards[i].id != CardId::INVALID) {
                    int w = search::Expert::getObtainWeight(s.cards[i].getId(), s.cards[i].isUpgraded());
                    if (w > bestCardScore) {
                        bestCardScore = w;
                        bestCardSlot = i;
                    }
                }
            }
            if (bestCardSlot >= 0) {
                Card chosen = s.cards[bestCardSlot];
                int cost = s.cardPrice(bestCardSlot);
                std::string cName = std::string(chosen.getName()) + (chosen.isUpgraded() ? "+" : "");
                search::GameAction(search::GameAction::RewardsActionType::CARD, bestCardSlot).execute(gc);
                json ev = json{
                    {"type", "shop"},
                    {"title", "Merchant's Shop"},
                    {"choice_text", "Bought " + cName + " (" + std::to_string(cost) + "g)"},
                    {"offered_cards", offeredCards},
                    {"offered_relics", offeredRelics},
                    {"offered_potions", offeredPotions},
                    {"remove_cost", removeCost},
                    {"picked_item", cName},
                    {"picked_card", serializeCard(chosen)},
                    {"gold_spent", cost}
                };
                attachGameSnapshot(ev, gc);
                pushEvent(gc, std::move(ev));
                boughtAnything = true;
                continue;
            }

            // 3) Buy affordable relic
            int buyRelicSlot = -1;
            for (int i = 0; i < 3; ++i) {
                if (s.relicPrice(i) != -1 && gc.gold >= s.relicPrice(i) && s.relics[i] != RelicId::INVALID) {
                    buyRelicSlot = i;
                    break;
                }
            }
            if (buyRelicSlot >= 0) {
                RelicId rid = s.relics[buyRelicSlot];
                int cost = s.relicPrice(buyRelicSlot);
                std::string rName = relicNames[static_cast<int>(rid)];
                search::GameAction(search::GameAction::RewardsActionType::RELIC, buyRelicSlot).execute(gc);
                if (gc.screenState == ScreenState::CARD_SELECT) {
                    json dummy;
                    drainCardSelect(gc, dummy);
                }
                json ev = json{
                    {"type", "shop"},
                    {"title", "Merchant's Shop"},
                    {"choice_text", "Bought " + rName + " (" + std::to_string(cost) + "g)"},
                    {"offered_cards", offeredCards},
                    {"offered_relics", offeredRelics},
                    {"offered_potions", offeredPotions},
                    {"remove_cost", removeCost},
                    {"picked_item", rName},
                    {"picked_card", nullptr},
                    {"gold_spent", cost}
                };
                attachGameSnapshot(ev, gc);
                pushEvent(gc, std::move(ev));
                boughtAnything = true;
                continue;
            }

            // Leave shop
            if (!boughtAnything) {
                json ev = json{
                    {"type", "shop"},
                    {"title", "Merchant's Shop"},
                    {"choice_text", "Browsed shop and left"},
                    {"offered_cards", offeredCards},
                    {"offered_relics", offeredRelics},
                    {"offered_potions", offeredPotions},
                    {"remove_cost", removeCost},
                    {"picked_item", "Leave Shop"},
                    {"picked_card", nullptr},
                    {"gold_spent", 0}
                };
                attachGameSnapshot(ev, gc);
                pushEvent(gc, std::move(ev));
            }
            search::GameAction(search::GameAction::RewardsActionType::SKIP).execute(gc);
            break;
        }
    }

    json run(std::uint64_t seed, int ascension) {
        auto t0 = std::chrono::steady_clock::now();

        GameContext gc(CharacterClass::IRONCLAD, seed, ascension);

        // 1) run_start
        json startEv = json{
            {"type", "run_start"}
        };
        attachGameSnapshot(startEv, gc);
        pushEvent(gc, std::move(startEv));

        // 2) Act 1 map + act_start
        checkNewAct(gc);

        // 3) Main game loop
        int outerGuard = 0;
        while (gc.outcome == GameOutcome::UNDECIDED && ++outerGuard < 5000) {
            checkNewAct(gc);

            switch (gc.screenState) {
                case ScreenState::BATTLE:
                    runBattle(gc);
                    break;
                case ScreenState::MAP_SCREEN:
                    handleMapScreen(gc);
                    break;
                case ScreenState::EVENT_SCREEN:
                    handleEventScreen(gc);
                    break;
                case ScreenState::REST_ROOM:
                    handleCampfire(gc);
                    break;
                case ScreenState::TREASURE_ROOM:
                    handleTreasureRoom(gc);
                    break;
                case ScreenState::REWARDS:
                    handleRewardsScreen(gc);
                    break;
                case ScreenState::BOSS_RELIC_REWARDS:
                    handleBossRelic(gc);
                    break;
                case ScreenState::SHOP_ROOM:
                    handleShop(gc);
                    break;
                case ScreenState::CARD_SELECT: {
                    json dummy;
                    drainCardSelect(gc, dummy);
                    break;
                }
                default:
                    gc.outcome = GameOutcome::PLAYER_LOSS;
                    break;
            }
        }

        if (gc.outcome == GameOutcome::UNDECIDED) {
            gc.outcome = GameOutcome::PLAYER_LOSS;
        }

        auto t1 = std::chrono::steady_clock::now();
        long long durationMs = std::chrono::duration_cast<std::chrono::milliseconds>(t1 - t0).count();
        std::string outcomeStr = (gc.outcome == GameOutcome::PLAYER_VICTORY) ? "VICTORY" : "DEFEAT";

        // Final run_end event
        json endEv = json{
            {"type", "run_end"},
            {"outcome", outcomeStr},
            {"final_floor", gc.floorNum},
            {"final_act", gc.act},
            {"total_turns", totalTurns},
            {"total_cards_played", totalCardsPlayed}
        };
        attachGameSnapshot(endEv, gc);
        pushEvent(gc, std::move(endEv));

        json meta = json{
            {"seed", seed},
            {"seed_str", SeedHelper::getString(seed)},
            {"ascension", ascension},
            {"agent", agentKind == AgentKind::MCTS ? "mcts" : "simple"},
            {"sims", mctsSims},
            {"character", "IRONCLAD"},
            {"outcome", outcomeStr},
            {"final_floor", gc.floorNum},
            {"final_act", gc.act},
            {"total_turns", totalTurns},
            {"total_cards_played", totalCardsPlayed},
            {"duration_ms", durationMs}
        };

        return json{
            {"meta", std::move(meta)},
            {"maps", std::move(maps)},
            {"events", std::move(events)}
        };
    }
};

std::uint64_t generateRandomSeed() {
    std::random_device rd;
    std::uint64_t now = static_cast<std::uint64_t>(
        std::chrono::high_resolution_clock::now().time_since_epoch().count());
    std::mt19937_64 gen(
        (static_cast<std::uint64_t>(rd()) << 32) ^ static_cast<std::uint64_t>(rd()) ^ now);
    // Keep within JS safe integer range [1, 2^52 - 1]
    constexpr std::uint64_t mask = (1ULL << 52) - 1;
    std::uint64_t s = gen() & mask;
    return s == 0 ? 1 : s;
}

bool isAllDigits(const std::string &s) {
    if (s.empty()) return false;
    for (char c : s) {
        if (c < '0' || c > '9') return false;
    }
    return true;
}

} // namespace

int main(int argc, char **argv) {
    bool hasSeed = false;
    std::uint64_t seed = 0;
    int ascension = 0;
    AgentKind agent = AgentKind::SIMPLE;
    int sims = 200;

    for (int i = 1; i < argc; ++i) {
        std::string arg = argv[i];
        if (arg == "--seed" && i + 1 < argc) {
            std::string val = argv[++i];
            if (isAllDigits(val)) {
                try {
                    seed = std::stoull(val);
                    hasSeed = true;
                } catch (...) {
                    std::cerr << "Invalid numeric seed: " << val << "\n";
                    return 2;
                }
            } else {
                seed = SeedHelper::getLong(val);
                hasSeed = true;
            }
        } else if (arg == "--ascension" && i + 1 < argc) {
            try {
                ascension = std::clamp(std::stoi(argv[++i]), 0, 20);
            } catch (...) {
                std::cerr << "Invalid ascension\n";
                return 2;
            }
        } else if (arg == "--agent" && i + 1 < argc) {
            std::string val = argv[++i];
            if (val == "simple") {
                agent = AgentKind::SIMPLE;
            } else if (val == "mcts") {
                agent = AgentKind::MCTS;
            } else {
                std::cerr << "Invalid agent (expected simple|mcts): " << val << "\n";
                return 2;
            }
        } else if (arg == "--sims" && i + 1 < argc) {
            try {
                sims = std::clamp(std::stoi(argv[++i]), 10, 50000);
            } catch (...) {
                std::cerr << "Invalid sims\n";
                return 2;
            }
        } else if (arg == "--help" || arg == "-h") {
            std::cerr << "Usage: sts_trace_runner [--seed <u64|seed_str>] [--ascension <0-20>] [--agent simple|mcts] [--sims <N>]\n";
            return 0;
        }
    }

    if (!hasSeed) {
        seed = generateRandomSeed();
    }

    // Redirect std::cout during simulation to guarantee pure JSON on stdout
    std::ostringstream sink;
    std::streambuf *origCout = std::cout.rdbuf(sink.rdbuf());

    json result;
    try {
        TraceRunner runner(agent, sims, seed);
        result = runner.run(seed, ascension);
    } catch (const std::exception &ex) {
        std::cout.rdbuf(origCout);
        std::cerr << "Simulation exception: " << ex.what() << "\n";
        return 1;
    } catch (...) {
        std::cout.rdbuf(origCout);
        std::cerr << "Unknown simulation exception\n";
        return 1;
    }

    std::cout.rdbuf(origCout);
    std::cout << result.dump() << "\n";
    return 0;
}
