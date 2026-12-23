# Your Phone at 3%: A One-Line Comedy Contest

[![make.fun bounty](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![rank](https://make.fun/badge/estrada6189/phone-at-3pct-line/rank.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![reward](https://make.fun/badge/estrada6189/phone-at-3pct-line/reward.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)

## The entry (129 characters, verified)

> I'm at 3%: tell the charger in your left coat pocket I died brave, and hide the 2:47 a.m. screenshots before Mom asks about Alex.

## Candidates and pairwise selection (specificity-first)

Question at each pairing: "which is most specific and feels most real?"
Generic dying-phone lines that could fit any device were discarded.

1. "I'm at 3% and seeing a bright light — it's just your flashlight, isn't it?"
2. "Tell my charger I loved her."
3. "At 3%, I can save your 6:15 alarm or your unsent 'we need to talk' text — pick one."
4. "I'm at 3%: your boarding pass, 47 open tabs, and I just drew straws, and I lost."
5. "My last words at 3%: the charger is in the blue tote, and Alex still hasn't read your 1:12 a.m. text."
6. "I'm at 3% and spending my final minute hiding your 2:47 a.m. screenshots from Mom."
7. "At 3%, I'm not dying, I'm just ghosting you like Alex did at 1:12 a.m."
8. "I'm at 3%: if I don't make it, the OTP, the alarm, and your ride home are coming with me."
9. "Tell the charger in your left coat pocket I died brave, and hide the 2:47 a.m. screenshots before Mom asks about Alex." (winner, with "I'm at 3%:" opener)
10. "I'm at 3%: dimming myself to save enough power to judge your 3 a.m. shopping cart."

Pairwise rounds: 2 lost to 9 (same charger joke, but 9 names where the
charger actually is); 1 and 10 lost to 6 (a visual pun / cart joke is
generic, 6 has an exact time and a person to hide from); 4 lost to 3
(three props blur, one forced choice lands); 3 lost to 5 (the unread
1:12 a.m. text is a receipt, not just a dilemma); 7 lost to 5 (ghosting
pun is clever but thinner); 8 lost to 6 (a list of threats vs. one
incriminating object); 5 lost to 6 (hiding evidence beats reporting it);
6 lost to 9 because 9 keeps 6's receipt and escalation, then adds the
left coat pocket — the charger was reachable all along — and names Alex,
so Mom's question has a specific, dreaded answer.

Receipt test: left coat pocket, 2:47 a.m. screenshots — exact place and
time, like evidence. Escalation test: the closing raises the stakes from
a dead phone to Mom interrogating you about Alex; a third party and a
consequence, not just a punchline.

## How it works

`main.py` (stdlib only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`) after asserting it is 1–140 characters.

Test:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-phone-3pct python3 -P -s main.py
cat /tmp/out-phone-3pct/entry.txt
```
