---
layout: post
title: "Michigander: Writing a Euchre Engine"
date: 2021-04-25 09:00:00 -0400
categories: code python
description: Notes on Michigander, my Python euchre engine, and the left bower, the one rule that makes euchre hard to code.
---

[Michigander](https://github.com/JacobMiske/Michigander) is a euchre engine I started in Python. Euchre is the card
game I grew up with in Michigan. Four players play in two teams of two. The deck has 24 cards, 9 through ace in
each suit. Everyone gets five cards, and each hand has a trump suit.

I started the project to keep my Python sharp. It turned out to be good practice at coding rules that have
exceptions. Version 0.1 plays a game in the terminal, and draws the cards with the
[`terminal_playing_cards`](https://pypi.org/project/terminal-playing-cards/) package.

## The rule that breaks the easy model

The easy way to model a card is a rank and a suit. The easy way to model "follow suit" is to play a card that
matches the suit that was led. Euchre breaks both with the bowers.

The jack of trump is the right bower, the best card in the game. The other jack of the same color is the left
bower, the second best. And the left bower counts as trump. It is not part of its printed suit.

Say hearts are trump. Then the jack of diamonds is the left bower. For every rule, it's a heart. You have to play it
if hearts are led and it's your only heart. You *can't* play it to follow diamonds.

So a card's printed suit and the suit it plays as are two different things. Every rule that checks a suit has to
use the second one.

The fix is to stop asking "what suit is this card?" and ask "what suit does this card play as, given trump?" I
call that the effective suit. Once you have that function, the rest of the rules fall out of it.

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

The jack of trump would also match `suit == trump`, but the bower checks run first. The order of those checks is
the rule.

A few tests show the bowers at work:

```python
# Hearts trump: right bower beats left bower beats the ace of trump
assert trick_winner([(0, 'AH'), (1, 'JD'), (2, 'KH'), (3, 'JH')], 'H') == 3
# Clubs trump, spades led: the left bower (JS) isn't in play, but JC trumps the ace of spades
assert trick_winner([(0, 'AS'), (1, 'JC'), (2, 'KS'), (3, '9H')], 'C') == 1
# With hearts trump, the jack of diamonds must follow a heart lead
assert legal_plays(['JD', '9S', 'AC'], 'H', 'H') == ['JD']
```

## What's next

Right now the code is one long script, and the README admits it. Here's the plan:

- Split it into `Card`, `Hand`, `Player` and `Game` classes, so I can test bidding and trick play on their own.
- Add computer players. First a simple one that plays by the usual rules of thumb, like leading trump when your
  partner called it, and not trumping your partner's winning card. Then try one that plays out random deals of the
  unseen cards and picks the move that wins most often.
- Add "going alone," where one player plays without their partner for extra points. It changes the turn order and
  the scoring.

Coding rules with exceptions is the same job as settling orders in [Tidewar](/wargames/tidewar/), the strategy game
on this site. In both, the trick was finding the one idea the exceptions are really about. Here it's the effective
suit. In Tidewar it's a unit's strength.

*Based on a shorter note on [my personal blog](https://www.jacobmiske.com/2021/04/michigander-euchre-engine.html).*
