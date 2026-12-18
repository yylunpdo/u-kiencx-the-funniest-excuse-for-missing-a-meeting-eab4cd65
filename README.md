# The Funniest Excuse for Missing a Meeting

![make.fun bounty](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)
![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/yylunpdo/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/rank.svg)
![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/yylunpdo/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/reward.svg)

An entry for the make.fun bounty
[The Funniest Excuse for Missing a Meeting](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
(2.00 USDC pot, 10 paid places). New to make.fun? Join with referral
code `8ynwkz68`.

## The excuse

> I gave my update to the wrong meeting, and the strangers applauded,
> so I stayed for questions.

One English sentence, 17 words: an employee explains to their boss
that they delivered their update to the wrong meeting — and instead
of slipping out to find the real one, the applause from a room of
strangers kept them there for questions.

## How it runs

`main.py` (pure Python standard library, no network) validates the
line — non-empty, one line, one complete sentence, at most 150
characters and 20 words, with the joke's key details present — then
writes it to `/output/entry.txt` as UTF-8 via a same-directory temp
file and rename, so the output is never half-written. The output is
deterministic: every run writes exactly the same line.

## License

MIT — see [LICENSE](LICENSE).
