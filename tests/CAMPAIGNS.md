# Campaign checks for A Nation of Romans

Use HOI4 1.20.* with only this mod enabled. Record the bookmark, DLC, game rules and campaign date. Check the debug error log after loading, completing a contract and receiving an event.

| Campaign | What to check |
| --- | --- |
| 1936, Liberal and coalition cabinets | Compare the 40-train grant and available aircraft with and without By Blood Alone. Before the vote the two starting spirits together should cost 15% stability and political power gain. After the vote find the new trees below the economy branches. Check the expanded ledger at the chosen UI scale. |
| Citizenship | Back the winning bloc and honour its language pledge, then compare a loss and a broken pledge. Try 39 and 40 identity, then 74 and 75. Verify the registrar and local language outcomes in the atlas event. Switch cabinets after the final focus. Only one government settlement should remain after a week. Repeat with the Crown’s two paths, Metaxas, Socialists and the Military Republic. |
| Districts | Finish the survey before the agrarian deadline. Compare both tenure options, two and four districts, and losing and retaking a district during a project. Confirm that a completed district cannot pay twice. |
| Contracts | Run the four-sector route in the README with ordinary savings. Lose a site mid-contract and check the single refund, factory release and ability to restart. Compare seven and eight works on the last day. Check the late route after timeout. Test the three loans at and just below their thresholds. Save and reload during repayment. Check the original debt balance stays closed. |
| Return | Save before the first 30-day arrival and again between 180-day waves. Check the fourth is the last, veteran awards go to free manpower, and families increase core population. Compare stability above and below 60% and different land settlements. |
| Anatolia | Test a Directorate breakthrough, an early Turkish capitulation and holding for 120 days. On separate runs take each reply. Check faction and guarantee restrictions before and after, the follow-up reward and the requirement for peace before resettlement. Repeat with Kurdish revolt disabled and Turkey set never to attack. |
| EMTO | At peace offer a guarantee to an independent member. Accept, refuse and start a war while an offer is pending. Check the two- and three-member thresholds after expulsion and subjugation. Verify the capstone with the starting borders and no supervised states. |
| 1939 and AI | Check 30 starting identity, settled Crown, no duplicated opening penalty and no repeat election. Observe an AI campaign to 1942 for focus choices, availability of civilian factories, recruitment and balance. |

## Imperial Themes

Run with debug logging, starting in 1936. Check scripted effects, dynamic tags, map highlights and save/reload behaviour in addition to the Python checks.

| Scenario | Expected result |
| --- | --- |
| George continues | Leave Romania’s guarantee of Turkey in place and add one for Byzantium. Check suspension before declaration. Hold for 120 days, march inland and wait until day 155. The protocol still applies. Check that the AI can send volunteers under the ordinary rules. Verify that eligible guarantees return after peace. |
| Early peace and breakthrough | Take each peaceful settlement in a separate run, then repeat with a Turkish breakthrough. Peace ends the restrictions. A breakthrough alone keeps them. Test with and without the Kurdish revolt. |
| Romanian intervention | Force a minor to join Turkey against GRE without its own goal. Capitulate Turkey. Check the targeted white peace, including with a theme fighting alongside GRE. Check day 181, an earlier enemy, an unrelated major war and a fresh declaration after peace. None should get this offer. |
| Focus layout | Search for Regional Order before paying the debt, then resolve it. Check all four branches below the claims tree. Take the economic council and The Road to Antioch. In a second run complete Themes of the Levant first. Verify states 453, 454, 455, 553, 554, 677, 680 and 799 and the alternate bypass. The pacification bureau still needs the mandate. |
| Wartime charter | Occupy a Turkish district with Ankara still fighting. Check the highlighted states and 35 PP cost. The subject should have a separate tag, its theme name, local cores and the appropriate war. Verify Byzantine cores, enemy capitals, contested districts and allied land stay out. Test an absent Lebanese or Syrian tag while at war with its colonial owner. |
| Borders and integration | Expand a theme after 300 days and verify its timer restarts. Save and reload. At peace check the 365-day requirement, 75 PP price and 180-day process. Interrupt with war or loss of control and verify one refund. Check that a regular puppet cannot use the shortcut. At completion verify resistance, 40/65 compliance floors, preserved claims and ordinary 50/80 thresholds. |
