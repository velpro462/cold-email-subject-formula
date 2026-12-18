# The Cold-Email Subject Line Formula

[![make.fun · u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/velpro462/cold-email-subject-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/velpro462/cold-email-subject-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

One reusable fill-in cold-email subject-line formula plus one filled example, 25 words / 160 characters total (limits: under 40 words, 1–280 characters):

> Formula: [Name], [similar peer] got [result] in [time]; want the playbook?
> Example: Maya, Northwind Dental got 31% fewer no-shows in 30 days; want the playbook?

The recipient's name earns the first glance, a similar peer's quantified result in a stated timeframe gives a concrete reason to care, and "want the playbook?" is a low-pressure, specific next step instead of a pitch. Four obvious slots — name, similar peer, result, time — refill for any recipient, offer, or sender.

## Why it won (MAX selection)

14 candidates were generated and every one scored against the judging criteria in their own order — on-subject (formula + filled example, under 40 words), then practicality, specificity, reusability, and craft, 5 points each (/20). The field included a trigger-event opener ("Saw [trigger], [Name] — [outcome] in [time]?", 18/20), a peer-proof taunt ("[Peer] got [result]; [company] next?", 18/20), a benchmark challenge ("your 18% vs their 7%", 16/20), a permission ask ("Can I send the 3-line audit?", 16/20), pain-point and "quick idea" variants (15–16/20), and the name-plus-result hybrid that eventually won (17/20 before refinement).

The top three were critiqued hard and refined twice each. The trigger opener stayed at 18/20: timely and specific, but it promises an outcome with no proof behind it. The peer-proof line improved to 18.5/20 once "next?" (a gimmick) became "worth a look, [Name]?" and a timeframe was added — the runner-up. The winner reached **19/20** by labelling the peer slot "[similar peer]" (relevance is explicit, not assumed), phrasing the result as a noun phrase so the example fills the formula word-for-word, and replacing the vague close with the concrete, low-effort offer of the playbook. It beat the runner-up on practicality — a named recipient and a tangible thing to say yes to — while matching its specificity and four-slot reusability.

## How it runs

`python3 main.py` asserts the entry is non-blank UTF-8 of 1–280 characters and under 40 words, checks the formula/example structure, creates `/output` if needed, and writes the entry to `/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).

Built for [make.fun](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68).
