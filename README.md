# Byzantium Reborn

An alternate history for Hearts of Iron IV 1.20.* centred on Byzantium, Turkey and the eastern Mediterranean.

In 1923 the Treaty of Lausanne left Greece in possession of Constantinople and the western Anatolian coast. In 1934 the Chamber restored the Roman state. Two years later, Parliament has still to decide who belongs to it, or how to pay for the war that created it.

## Starting a campaign

Use a fresh **1936** game for the full campaign. The 1939 bookmark starts with a constitutional settlement already in place. Select Byzantium (GRE) and open **History of the Restoration** under Decisions to read five optional chapters. The Imperial Treasury & Senate panel tracks the election, debt and opposition. Hover over ethnic tension for provincial trust and the electoral mandate.

The 100-day election opens with Tsaldaris and the Royalists against Sofoulis and the Democrats. A close election can go to a contested count. The winning bloc governs even if you backed its opponent. Only the winning platform carries debt commitments into government. An honoured nationalities pledge gains backing. Breaking it costs trust, parliamentary support and two years of political influence.

The agrarian crisis starts immediately. Support at zero brings a communist coup. Reach 75 for immediate resolution, spend political power to settle at 70, or maintain at least 70 until the deadline. The Peasant Debt Moratorium contributes eight points while the crisis is active.

## Six political branches

| Government | Choices and pressures |
| --- | --- |
| Crown | Constitutional government or personal rule under George II. The Venizelist officers can intervene at 75 anger. |
| Liberals | Bring Alexander back as a ceremonial sovereign or proclaim a republic. Keep the officer corps loyal while negotiating credit. |
| Social Democrats | Govern with the Socialist and Agrarian coalition. Choose Papandreou’s welfare programme or Svolos’s cooperatives. |
| Fourth of August | Metaxas moves at 75 discontent under democratic rule. His successors compete after January 1941 once the regime has chosen its direction. |
| Military Republic | Plastiras can restore civilian authority or retain the junta. The officer corps will remember the terms. |
| Socialists | Secure the garrisons, ports and villages. Soviet aid can save the revolution and cost it its independence. |

Army, navy, air and economic development vary with the regime. Government-specific crises begin in 1938. Game rules can steer the AI through different political and regional outcomes.

## The Roman Question

The existing political focuses settle the status of the provinces through a charter, civic protections, workers’ councils, compulsory Greek schooling or coercive administration. A later regime can replace the settlement. Provincial trust starts at 50 in 1936. Below 35 it hurts recruitment and increases ethnic tension by 20%. At 65 it helps recruitment and lowers tension by 20%. Hear petitions, decide what the census records and weigh emergency recruitment against future trust.

In a 1936 campaign, the **Straits conference** can convene from July once the government is established and controls Constantinople. Britain, France, Italy, Turkey and the Soviet Union can submit proposals. Thirty days later, choose among the available terms, national administration or fortification. The naval options use docking rights, construction and national spirits. Vanilla map passage rules remain in force.

## The Anatolian offensive

Turkey can pursue a Kemalist settlement or a Directorate offensive. Watch the mobilisation warning. Once the offensive starts, the Directorate has 120 days to take Smyrna, Bursa and Izmit. Turkey’s mission resolves the war clock for both countries.

| Situation | Outcome |
| --- | --- |
| Byzantine forces take Ankara during the offensive | Early regime collapse and army losses |
| All three objectives taken or Byzantium capitulates | Directorate victory |
| Two held at the deadline | Offer partition if Turkey controls both directly, or dismiss the commander |
| One held | Offer mutual withdrawal or mobilise another class |
| None held | Regency and possible Kurdish uprising, subject to the game rule |

Peace offers are restricted to local conflicts. Partition transfers only the two occupied provinces after acceptance. A Byzantine defeat brings displaced families, a confidence vote and a chance to organise a return. A wider war continues under ordinary HOI4 rules.

## The regional endgame

* **Provincial Charters** appear as eligible claims come under full control. Anatolia, the Balkans, the Levant, Egypt and Libya, Italy and Western Europe have separate settlements. Direct prefectures add one point of tension each while non-core land is held. Local assemblies require civilian spending. Normal route limits and compliance thresholds still apply, 50% for standard claims and 80% for extended claims. Authoritarian George can pursue Justinian’s Dream and debate the capital once Rome becomes a core.
* **Eastern Mediterranean Treaty Organization** members can exchange guarantees by consent. Joint readiness unlocks exercises, a customs area and unified command. Three independent ratifications sustain a voluntary federation with shared defence and construction benefits. Members keep their territory and factions. A neglected aid request can lead to withdrawal.
* The Imperial Economic Development Council, socialist commonwealth, New Varangians, flag selection and regional puppet themes remain available on their respective routes.

## Installation

1. Download or clone the mod and put the folder containing `descriptor.mod` at `Documents/Paradox Interactive/Hearts of Iron IV/mod/byzantium_reborn`.
2. Register the local mod in the Paradox Launcher, or copy `descriptor.mod` one level up as `byzantium_reborn.mod` and add the line `path="mod/byzantium_reborn"` to that copy.
3. Enable Byzantium Reborn in a 1.20.* playset. Other mods replacing Greek or Turkish content, the affected states or railways may conflict.

## Verification and artwork

Run `python3 tests/test_settlement.py` for the static checks. See [campaign test cases](tests/CAMPAIGNS.md) for checks that need HOI4. The portraits of Alexander and Maniadakis are AI-generated interpretations for the alternate timeline. The ballot, charter and EMTO focus badges are original designs.
