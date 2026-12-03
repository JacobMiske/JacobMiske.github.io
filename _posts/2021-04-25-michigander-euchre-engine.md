---
layout: post
title: "Michigander: Writing a Euchre Engine"
date: 2021-04-25 09:00:00 -0400
categories: code python
description: Notes on Michigander, a Python euchre engine, and the one rule that makes euchre tricky to model, the left bower.
---

[Michigander](https://github.com/JacobMiske/Michigander) is a euchre engine I started in Python. Euchre is the
trick-taking card game I grew up with in Michigan: four players in two partnerships, a 24-card deck (9 through ace
in each suit), five cards each, and a trump suit chosen every hand. I started the project to keep my Python sharp,
and it turned out to be a good exercise in modeling rules that have exceptions.

The first release (0.1) plays a game in the terminal, with card art drawn by the
[`terminal_playing_cards`](https://pypi.org/project/terminal-playing-cards/) package.

## The rule that breaks the obvious model

The obvious model of a card is a `(rank, suit)` pair, and the obvious model of following suit is "play a card
whose suit matches the led card." Euchre breaks that model with the **bowers**:

- The jack of the trump suit (the **right bower**) is the highest card in the game.
- The jack of the *other suit of the same color* (the **left bower**) is the second highest, and **it counts as a
  trump card**, not a card of its printed suit.

If hearts are trump, the jack of diamonds is the left bower. For every rule it is a heart: it must be played to
follow a heart lead, and it *can't* be used to follow a diamond lead. The printed suit and the suit the card plays
as are different things, and every piece of logic that touches suits has to use the second one.

The clean fix is to stop asking "what is this card's suit" and instead ask "what is this card's **effective suit**
given the trump suit." Once that function exists, the rest of the rules follow from it.

```python
SAME_COLOR = {'H': 'D', 'D': 'H', 'S': 'C', 'C': 'S'}
ORDER = ['9', '10', 'J', 'Q', 'K', 'A']

def effective_suit(card, trump):
    """card like 'JD' or '10H'. The left bower plays as trump."""
    rank, suit = card[:-1], card[-1]
    if rank == 'J' and suit == SAME_COLOR[trump]:
        return trump
    return suit

def power(card, trump, led):
    """Higher wins the trick. Cards off both the trump and led suits can't win."""
    rank, suit = card[:-1], card[-1]
    if rank == 'J' and suit == trump:
        return 100                       # right bower
    if rank == 'J' and suit == SAME_COLOR[trump]:
        return 99                        # left bower
    if suit == trump:
        return 50 + ORDER.index(rank)    # A K Q 10 9 of trump
    if suit == led:
        return ORDER.index(rank)
    return -1

def legal_plays(hand, trump, led):
    """You must follow the led suit (by effective suit) if you can."""
    follow = [c for c in hand if effective_suit(c, trump) == led]
    return follow or hand

def trick_winner(plays, trump):
    """plays: list of (player, card) in play order; the first card was led."""
    led = effective_suit(plays[0][1], trump)
    return max(plays, key=lambda pc: power(pc[1], trump, led))[0]
```

The jack of trump would also match the `suit == trump` branch, but the bower checks run first. The order of those
checks *is* the rule.

A few tests show the bowers doing their job:

```python
# Hearts trump: right bower beats left bower beats the ace of trump
assert trick_winner([(0, 'AH'), (1, 'JD'), (2, 'KH'), (3, 'JH')], 'H') == 3
# Clubs trump, spades led: the left bower (JS) isn't in play, but JC trumps the ace of spades
assert trick_winner([(0, 'AS'), (1, 'JC'), (2, 'KS'), (3, '9H')], 'C') == 1
# With hearts trump, the jack of diamonds must follow a heart lead
assert legal_plays(['JD', '9S', 'AC'], 'H', 'H') == ['JD']
```

## What's next for the engine

The 0.1 code is one long script, and the README says as much. The plan:

- **Structure.** Split it into `Card`, `Hand`, `Player` and `Game` classes, so the bidding round and the play
  of tricks can be tested separately.
- **Computer players.** Start with a rule-based player that follows the standard heuristics: lead trump when your
  partner called it, and don't trump your partner's winning card. Then compare it against Monte Carlo play-outs of
  the unknown cards.
- **Going alone.** Support the option of playing without your partner for extra points, which changes the turn
  order and the scoring.

Modeling a rule set with exceptions like this is the same problem as adjudicating orders in
[Tidewar](/wargames/tidewar/), the strategy game on this site. In both, the trick is finding the one concept (here
the effective suit, there a unit's strength) that the exceptions are really about.

*Adapted from a shorter note on [my personal blog](https://www.jacobmiske.com/2021/04/michigander-euchre-engine.html).*
