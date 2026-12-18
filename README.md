# Byzantium Reborn (HOI4 1.20.1)

A Hearts of Iron IV **1.20.1** (`supported_version="1.20.*"`) overhaul and alternate-history mod featuring a restored **Byzantium** centered on Constantinople in 1936.

## Imperial Themes

### Keeping the Anatolian war local

The 120-day clock now decides who won the offensive. Choosing to march inland or suffering a Turkish breakthrough leaves the **Anatolian Protocol** in force until peace or capitulation. Guarantees of both sides are suspended, faction entry and calls are restricted, and the AI is discouraged from joining. Normal volunteer rules still apply. Independent declarations, human players and other scripted wars can still affect the region.

If a minor like Romania joins Turkey anyway, look under the **Turkish Border Crisis** decisions after Turkey falls. **Sign a Separate Armistice** is free for 180 days. It targets an independent AI minor recorded fighting alongside Turkey against Byzantium, without prior hostilities or a bilateral war goal. Major powers, outside factions and opponents fighting unrelated enemies are excluded. The offer needs a campaign that recorded the intervention. An old save already stuck at war cannot reconstruct that history.

### Finding the eastern campaigns

Search the focus tree for **Regional Order in the Eastern Mediterranean** below the territorial claims, two rows below **Low Countries Claims**. It requires a settled government and resolution of the debt crisis. The **Imperial Economic Development Council** and **Mandate of the Autokrator** remain mutually exclusive.

Authoritarian George can now take **The Road to Antioch** directly to the right of **Northern Balkan Claims** under **Justinian’s Dream**, including after choosing the economic council. It grants the same eight claims as **Themes of the Levant** under **Mandate of the Autokrator**. The other focus can be bypassed. Use the existing territory demand decision for the claims.

### Governing occupied land

1. Open **Decisions → Provincial Administrations** after settling the government. Spend **35 political power** to give a local subject ownership of the highlighted districts, including during war. Each district must be fully controlled, outside your cores and a core of the selected country. It must belong to Byzantium or a current enemy. The source country must be absent or at war with Byzantium. Enemy capitals are reserved. Overlapping claims go to whichever administration receives the land first.
2. The administration gets local cores and takes over garrison duties. It joins the fight against the former enemy owners of its districts. The original enemy government remains separate. Later handovers expand the same subject and restart the one-year waiting period. These 32 administrative templates use the existing puppet names and colours. The AI does not initiate transfers or integration.
3. Complete **Regional Order in the Eastern Mediterranean**. After a year of local rule and once both sides are at peace, spend **75 political power** to integrate the provisional administration in **180 days**. It must still be your direct subject, control its lands and have no subjects. Interruption refunds the cost. Ordinary puppets and supervised states retain their own autonomy rules.
4. Integration returns the territory to direct rule. Returning districts lose 10 resistance points. Eligible claimed states get a compliance floor of 40% in the standard belt or 65% elsewhere. The existing political limits and automatic core thresholds of 50% and 80% still apply. Unclaimed land and ineligible territory can require garrisons again.

## Captains of Industry

Start a fresh 1936 game. The crisis determines your initial firms. George’s royalists must also settle the powers of the Crown. **The National Reconstruction Programme** opens a government charter in **Decisions → Captains of Industry**.

For a manpower campaign, elect the Social Democrats, appoint the Agricultural Bank, then **Federate the Workshops**. Workers’ Housing offers 160 recruits a week in place of the bank’s percentage bonus. Later, a civilian contract at Bursa releases 12,000 drivers.

See the [full company and project guide](CAPTAINS.md) for the seven charters, industrialists, portraits and DLC differences.

## A Nation of Romans

Start in **1936** for the full story. The citizenship and development focuses sit below the economic branches. After the election or change of government, open the Imperial Treasury & Senate panel to track identity, rural projects, development finance, works, arrivals and independent treaty partners.

### An opening for a small democracy

1. For early manpower, take **Count Every Household** and **One Register of Citizens**. If the agrarian deadline is close, prioritise **Title to the Tiller** and **Survey the Holdings**. The survey adds ten support while the crisis is active.
2. Begin **Define Roman Citizenship**. Your response to a pension claim can honour the winning bloc’s language pledge. Follow it with schools and civil service reform. At 40 identity the initial penalty ends. At 75, complete both branches and settle the government to finish **A Nation of Romans**. Seven different national settlements follow the government in office. The new opening penalty comes out of the former Turkish Opposition penalty.
3. **Passage Home** brings four waves of returnees. Higher stability, protected homesteads, a successful defence and a mature industrial base increase arrivals. Most returnees enter the population of controlled core states. Choosing veteran instructors also puts 7,500 manpower directly into the reserve.
4. Run district projects in parallel with focuses. Two projects unlock machinery pools and four unlock canneries. The full farming sequence releases 36,000 manpower, or 46,000 with machinery societies, including the Thessalian harvest. Clinics, equal pay and district reserves support longer-term recruitment.

### Financing industry

**The National Reconstruction Programme** starts a five-year target of eight contracts. Missing the deadline costs five credit, and construction can continue. Each contract needs one fund and ties up two civilian factories for 105 or 140 days. A lost district returns its reserved fund. Each sector has a first investment and an expansion.

A domestic route opens steel in Salonika, rolling stock in Edirne, the Polytechnic in Constantinople and ammunition in Piraeus. Take the Standards Commission after two sectors and the provincial bank for another fund. After four sectors the Second Appropriation unlocks expansions. Public savings can finance the remaining contracts, even if the old war debt is unpaid. The four sectors above can complete all eight contracts on the starting map.

After the old debt is settled, choose bonds at 50 credit, British credit at 40 or German equipment at 35. Each facility is available once, with fewer than three funds on hand and no other advance outstanding. Payment comes from the assigned factories. Domestic bonds recover their credit cost at maturity. Foreign contracts leave a five-point cost and give research assistance.

### After the campaign

Holding out for 120 days or forcing Turkey to capitulate during the offensive opens **The Miracle of Anatolia**. Accept indemnities for civilian reconstruction, waive them for a frontier pact, or continue inland under the Anatolian Protocol. **The Terms of Victory** pays the corresponding reward. A Turkish breakthrough gives a surviving government a choice between troops and workshops. The domestic programme also works when Turkey never attacks.

For a democratic endgame, found the Eastern Mediterranean Treaty Organization (EMTO), complete Joint Readiness and convene **The Salonika Congress**. Independent members count towards the Common Market at two and the Defence Council at three. The bonuses follow membership each week. Optional bilateral guarantees are real commitments and can outlast EMTO membership. **A Seat at the Peace Table** requires three independent partners, national identity, industrial maturity and the year 1940 or later. It confers influence and a reserve allocation event. Vanilla peace conference rules still apply.

Run `python3 tests/test_nation.py` for static checks. See [campaign checks](tests/CAMPAIGNS.md) for in-game verification.

## Key Features
- **1936 Alternate-History Start:**
  - Restored Byzantine state centered on **Constantinople (`797`)**, owning Eastern Thrace (`341`), Izmit (`347`), Bursa (`340`), and Izmir/Smyrna (`339`) alongside mainland Greece.
  - Rebalanced 1936 OOBs and updated Greece–Thrace–Western Anatolia railway connections.
  - Vanilla Battle for the Bosporus Greek parliamentary loyalty/debt/election decision chains and hidden modifiers disabled cleanly, with political-alignment advisor/company/MIO checks.
  - Byzantium knows how to build civilian trains and receives 40 in the 1936 stockpile. With By Blood Alone, domestic interwar fighter, close support, naval bomber and tactical bomber designs are available immediately. Legacy aircraft use the existing fighter and bomber technology.
- **The Anatolian Protocol**
  - Turkey’s scripted offensive suspends guarantees on both sides before the declaration. The Anatolian Protocol continues through a prolonged campaign until peace or capitulation.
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
