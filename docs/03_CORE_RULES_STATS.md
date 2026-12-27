
# 🎯 WARBRICK — Core Stats System: "The Clash"

*One resolution mechanic for infantry firefights, mecha duels and boarding actions alike. If you can count to six with your fingers, you can play WARBRICK.*

---

## 1. The Five Core Stats

Every unit card has at most five numbers on it. That's the whole system:

| Stat | What it does | Typical range |
|---|---|---|
| **MOV** | How far a squad moves per turn, in studs | 5–9 (vehicles up to 18) |
| **SAVE** | The number you need on a defense die to cancel one hit. Lower is better | 2+ (elite armor) → 6+ (none) |
| **AD** (Attack Dice) | How many dice your attack rolls | 2–7 depending on weapon & squad size |
| **Hit Target** | What each attack die needs to score a hit | Usually 4+, some weapons 5+ or auto-hit |
| **DD** (Defense Pool) | How many dice the defender rolls when attacked | The printed DEFENSE POOL on the unit card; if a card omits it, derive as SAVE + cover bonus, capped at incoming hits* |

\* *You never roll more defense dice than incoming hits — no one gets lucky off-screen. Vehicles and Brickmechs always use their card's printed DEFENSE POOL (armor is a different system from saves); cover bonuses apply to that pool the same way they apply to squad saves.*

---

## 2. Resolving an Attack: THE CLASH 🎲

```
STEP 1 — ATTACKER ROLLS AD DICE
         Each die that meets or beats the Hit Target = a HIT.

STEP 2 — DEFENDER ROLLS DD DICE (up to the number of hits)
         Each die meeting the SAVE target cancels one hit.

STEP 3 — NET DAMAGE = Hits − Saves (minimum 0)
         • Squads: remove that many minifigs from the unit.
         • Vehicles/Brickmechs: remove that much Structure.
         • Operatives: each net damage = 1 wound; at Wounds ≥ their
           max, they fall ("The Last Stand" applies if attached).

STEP 4 — CRITICAL SNAP!
         Any natural 6 on an ATTACK die adds +1 damage beyond the math
         above (once per attack) and earns a free taunt. Natural 6s on
         DEFENSE dice do NOT auto-save — saves are honest numbers here.
```

### Worked example: Rifle Squad vs. Forest Ambush
**Attacker:** Line Infantry squad, rifle `AD 4 @ 4+`, attacking a squad hiding behind Fortified Ruin cover (+1 save).
- Attacker rolls 4 dice → three 5s and one 2 → **3 hits**.
- Defender's Save is 4+, +1 from cover = needs 3+. Rolls DD equal to the number of hits (capped by pool) → say 3 dice, two succeed → **2 saves cancel**.
- Net damage: 3 − 2 = **1 minifig removed.** The ambush squad drops from 5 to 4. Fair trade; both sides feel it.

---

## 3. Why this is balanced for home play (the math)

Home games die when one side snowballs. WARBRICK's knobs are deliberately small:

- **Hit Target of 4+** means roughly a 50% hit rate per die — predictable, no swingy outliers except Critical Snaps.
- **Saves cancel hits one-for-one**, so armor is linear and legible: Save 2+ cancels ~83%, Save 5+ cancels ~17%. No dice math required at the table; players internalize it in a battle.
- **Defense pool caps at incoming hits** — no "I rolled eight saves against two shots" moments.
- **Squad attrition is gradual.** Losing one model per exchange means fights last 3–5 activations, which keeps turn times fast and tension high without wiping armies off the table in round one.

### Balance sanity check (default skirmish)
| Matchup | Expected outcome over ~4 exchanges |
|---|---|
| Line Infantry vs Line Infantry | Both squads lose ~2 models each; Momentum decides who holds objectives |
| Assault Troops vs Elite Guard (in cover) | Attackers struggle without flanking/Peek — terrain matters, as designed |
| Battle Tank vs Skirmishers in the open | Squads evaporate unless they use forest cover or tie up the tank in melee |
| Brickmech vs 2 squads + Operative | Mech dominates while its Reactor is hot; overheat turns are when heroes shine |

The pattern to enforce with house armies: **no unit should beat every other unit.** Every archetype has a hard counter (mechs lose to swarms and flanking crews, elite guards lose to massed fire and objectives they can't hold). Counter-play is the fun.

---

## 4. Momentum 🔥 — The Army-Wide Fuel

Momentum makes WARBRICK feel like an *army* fighting, not a list of solos. It's shared by your whole side:

**Earn +1 Momentum when:**
- You score a Critical Snap (natural 6 on any attack die)
- You destroy an enemy unit in the fight
- You hold an objective at end of turn (+1 per objective held)

**Spend 1 Momentum to:**
- **Reroll** any one dice pool you just rolled (attacker or defender may spend — defense rerolls are legal!)
- **Push:** a friendly squad moves +2 studs this activation, ignoring terrain costs for that move only
- **Overdrive** (mechs/vehicles with the keyword): +2 Attack Dice on its next attack

**Limits:** max pool of 3 · max 2 Momentum spent per unit per turn. These limits are what keep big armies from chain-detonating small ones — respect them and games stay close.

---

## 5. Turn Structure & Activation

1. **Command Phase.** Both players secretly pick a Command Card (any card: index cards, playing cards, blank paper). Reveal simultaneously; higher number activates first. Ties → defender goes first. *This single roll replaces initiative rolls and makes bluffing part of the game.*
2. **Activation Phase.** Activate one unit at a time, alternating sides after each activation (alternating = less alpha-strike snowballing). A squad may: Move → then Shoot **or** Fight (not both) → use special rules. Vehicles move on their card's speed; Brickmechs roll the Reactor Die first thing.
3. **End Phase.** Collect Momentum, check objectives, remove casualties from memory (they're already off the table).

---

## 6. Shooting & Fighting in practice

- **Ranged attacks:** any unit with a ranged weapon may shoot units within its listed range and LOS. Terrain cover applies as per [Map & Terrain](01_MAP_AND_TERRAIN.md#2-elevation--cover--bricks-are-higher-than-bricks).
- **Melee (Contact Range):** when bases touch, the fight becomes simultaneous: attacker rolls AD, defender rolls DD at its *melee* save. Both sides add +1 AD for every model still standing in a squad of 4+ ("weight of numbers"). Melee is where broken squads go to die — or shine.
- **Overwatch-style reaction (optional):** spend 1 Momentum *before* your opponent's activation to let one unit shoot at half AD against a moving target. Great rule for teaching new players that defense isn't passive.

---

## 7. The Skirmish Roster (points-free mode) 🤝

For friends who just want to play tonight: **both sides pick from the same list** — no points, no army-building asymmetry.

| Slot | Pick one |
|---|---|
| Squad A | Line Infantry / Assault Troops / Skirmishers |
| Squad B | Any second squad (different archetype encouraged) |
| Support | One Operative **or** one Vehicle **or** one Brickmech |
| Objective plan | Standard 3-objective deployment (see Map doc §5) |

This mode is the fastest path to a great first game and the best place to test homebrew units. When both armies feel right, graduate to campaign points:

### Points sketch for army building (optional layer)
- Squad base cost by archetype + wargear upgrades (+10–30% each)
- Operatives: 75–150 · Vehicles: 100–200 · Brickmechs: 250–400
- **Rule of One:** max one Big Brick per army; max two Brickmechs. Prestige units are punctuation, not paragraphs.

---

## 8. Teaching WARBRICK to a friend (60-second pitch)

> "Roll dice until the enemy is smaller than you. Higher terrain gives better saves. A natural six means something dramatic happens and everyone gets to gloat for one second. Momentum lets your whole army cheat physics once per turn, but only three times at most. That's it — now pick a side."
