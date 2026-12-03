# Design — One Emoji for Your Wallet Today: 🕳️

## The entry

One fixed emoji, written by `main.py` to `/output/entry.txt`:

> 🕳️ — U+1F573 HOLE, one code point, 4 bytes UTF-8, no variation selector
> (Emoji_Presentation=yes), no trailing newline, nothing else.

"My wallet is a black hole — money goes in and never comes out."

## Why this emoji

The competition's judge weighs five criteria in strict order: (1) shows
what a wallet looks like today, (2) funniest, (3) most painfully accurate,
(4) instantly understood by every trader, (5) exactly one emoji.

- C1: a hole IS the wallet. Faces (🫠 melting, 🥲 tearful) show a reaction
  to the wallet, not the wallet itself; a face that does not show what the
  wallet looks like loses to one that does.
- C2: a black hole is a sharper comic hit than a drained battery (🪫) or a
  generic RIP headstone (🪦) — the wallet does not just die, it actively
  swallows money and gives nothing back.
- C3: the drain is ongoing, not final. A trader's wallet does not end once;
  money keeps disappearing into it, day after day. That is the painful part.
- C4: one glance, no translation. A battery needs a beat ("wallet = phone
  battery?"); a hole needs none. Obscurity for its own sake does not count,
  and this lane is the opposite of obscure.
- C5: exactly one code point, 4 bytes — the smallest possible entry, which
  also wins any byte-size tie-break.

## How it was chosen

Six candidates played a pairwise tournament under the five criteria in
strict order. 🕳️ won 5-0 (see CANDIDATES.md): it beat 🫠 and 🥲 on C1, 🪫
on C2/C3, 🪦 on C3, 🦗 on C1. Runner-up 🪫 (4-1). The generic money lanes
💸 📉 🚀 😭 🤑 were dropped without a game: the one direct precedent, 🤗
winning one-emoji-one-smile, shows a specific mood with a story beats
generic money emojis. The field at build was 900 submissions with a blind
leaderboard, so no live rival texts were visible; the pick was tested
against resolved one-emoji precedents only.

## Determinism and the gate

`main.py` takes no input, reads no clock, has no branches and writes a
constant, so every run is byte-identical. It asserts the gate before
writing: 1–280 characters, no surrounding whitespace, printable, exactly
4 bytes UTF-8. The replay was run twice locally and the sha256 of
`/output/entry.txt` matched both times (see CHECK.md).

## What this entry is not

It does not copy any house fixed text: the anchors are sealed, and a hole
shares no wording with any published house text or verified winner line. It
does not address the judge, and it carries no shock value.
