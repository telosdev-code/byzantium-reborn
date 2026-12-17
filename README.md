# Byzantium Reborn (HOI4 1.20.1)

A Hearts of Iron IV **1.20.1** (`supported_version="1.20.*"`) overhaul and alternate-history mod featuring a restored **Byzantium** centered on Constantinople in 1936.

## Key Features
- **1936 Alternate-History Start:**
  - Restored Byzantine state centered on **Constantinople (`797`)**, owning Eastern Thrace (`341`), Izmit (`347`), Bursa (`340`), and Izmir/Smyrna (`339`) alongside mainland Greece.
  - Rebalanced 1936 OOBs and updated Greece–Thrace–Western Anatolia railway connections.
  - Vanilla Battle for the Bosporus Greek parliamentary loyalty/debt/election decision chains and hidden modifiers disabled cleanly, with political-alignment advisor/company/MIO checks.
  - Byzantium knows how to build civilian trains and receives 40 in the 1936 stockpile. With By Blood Alone, domestic interwar fighter, close support, naval bomber and tactical bomber designs are available immediately. Legacy aircraft use the existing fighter and bomber technology.
- **The Anatolian Protocol**
  - Turkey's scripted offensive suspends guarantees of Byzantium before the declaration. Both sides retain existing faction membership but cannot call allies, form factions or join new ones during the challenge. The protocol ends on a Turkish breakthrough, an early peace or the Byzantine reply to the armistice. Continuing the war after that choice risks intervention.
- **Democratic development**
  - Either elected democratic cabinet can open **Count Every Household** and **One Register of Citizens** for 25,000 manpower and an extra 0.5 percentage points of recruitable population in 70 days. **Title to the Tiller** also helps resolve an active agrarian crisis.
  - Take **The Commonwealth Schools** for recurring recruits. Cooperative loans at the development bank add more recruits, while arsenal loans favour military production. The first borrowers determine the extra reward from **The First Public Dividend**. Completing that focus satisfies the industrial requirement for the fifth research slot even with 45 or fewer factories.
  - Start a fresh 1936 game for all changes. Previously completed focuses do not pay out again.
- **The 1936 Snap Election:**
  - Parliament has failed to settle the reconstruction debt and the nationalities question, so a snap election is called on day 1. Back the **Royalist bloc** (Tsaldaris and the Crown) or the **Democratic bloc** (Sofoulis's Liberals), then campaign for 100 days with rallies, a press campaign, debt and nationalities platforms, agrarian pledges, endorsements and a risky rigged count, while the opposition campaigns back and random campaign events intervene.
  - The **winning bloc decides the political tree**, whichever side you backed. A democratic win offers a Liberal cabinet or a Liberal–Socialist & Agrarian coalition (the Social-Democratic tree). The reconstruction debt repayments begin only when the new government takes office.
  - **In the background:** the Metaxas faction and the communists are not on the ballot. **Officers' discontent** is tracked in the Imperial Treasury & Senate panel; under a democratic government it drifts every week and, at 75, Metaxas launches the **Fourth of August** (yield, defy, or bring him into the cabinet; defiance can end in a standoff or civil war). Under the Crown, **Venizelist anger** can bring **Plastiras** and the Military Republic instead.
  - The **agrarian crisis** runs separately from day 1. If it fails, the communists seize power in a coup, cancelling the election if it has not yet been held.
- **Modernized 1.20.1 National Focus Tree:**
  - **Pacing:** 35-day political opener, 56-day standard focuses, and 70-day research-slot capstones.
  - **3-Way Constitutional Split:**
    - **Democracy:** Constitutional Commonwealth, Anatolian Civic Reconciliation, and joining the Allies.
    - **Monarchy:** Crown and Patriarch under Emperor George II, branching into either **Stand Alone** (Imperial Pact, choice of force or charter reconciliation) or **Join the Axis** (keeping Emperor George II), plus exclusive access to **Justinian's Dream**.
    - **Socialism:** State secularization branching into **Join the Comintern** (with force pacification) or a **Stand-Alone Socialist Regime** under Markos Vafiadis (with Anatolian Workers' Councils reconciliation).
  - **Megali Idea & Justinian's Dream:** Territorial claims and regional integration decisions across the Mediterranean, Balkans, and Anatolia, plus the **New Varangians** guard decisions and imperial flag selector.
  - **1.20.1 Military & Economy Systems:** Evolving Dynamic Modifiers (`BYZ_imperial_army_dm`, `BYZ_imperial_air_force_dm`, `BYZ_imperial_navy_dm`, `BYZ_imperial_economy_dm`), Doctrine Mastery (`add_mastery` & `add_mastery_bonus`), MIO investment, Special Project Experimental Facilities (`land_facility`, `air_facility`, `naval_facility`, `nuclear_facility`), coal mining, a hydroelectric dam, and synthetic fuel/rubber expansion.

## Installation (Local Mod Folder)
1. Clone or download this repository into your HOI4 mod folder as `byzantium_reborn`:
   - Windows: `%USERPROFILE%\Documents\Paradox Interactive\Hearts of Iron IV\mod\byzantium_reborn`
2. Ensure a companion `.mod` file (`byzantium_reborn.mod`) exists in `Documents\Paradox Interactive\Hearts of Iron IV\mod\` pointing `path="mod/byzantium_reborn"`, or register it as a local mod in the Paradox Launcher using `descriptor.mod`.
3. Enable **Byzantium Reborn** in the Paradox Launcher (`1.20.*`).
