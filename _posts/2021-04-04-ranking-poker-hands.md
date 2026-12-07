---
layout: post
title: "Ranking Poker Hands with One Sort Key"
date: 2021-04-04 09:00:00 -0400
categories: code python
description: Comparing two five-card poker hands, ties and all, by turning each hand into a tuple that Python can compare.
---

I've been working through Project Euler problems in my spare evenings. Problem 54 gives you a long list of poker
hands and asks who wins each one. Each player has five cards.

Naming a hand is easy: a pair, a flush, a full house. Ties are the hard part. When both players have two pair, or
both have a flush, you have to compare the cards in just the right order.

My first idea was to write a separate branch for each kind of tie. That got long fast, and I kept getting it wrong.
What worked better was turning each hand into a sort key. A sort key is a tuple that compares the right way with a
plain `>`. Then all the tie rules live in how you build the tuple.

(Project Euler asks people not to post answers, so this shows the method, not the answer.)

## The idea

Each hand gets a key like `(category, ranks)`:

- `category` is a number from 0 (high card) to 8 (straight flush).
- `ranks` lists the card values in the order poker compares them.

Python compares tuples one item at a time. So the category decides first, and the ranks only matter when the
categories match.

The neat part is that one rule gives the right order for every kind of hand. Sort the values by how many times
they show up, then by value, highest first.

| Hand | Groups, as (count, value) | Order to compare |
|---|---|---|
| K K 4 4 9 | (2,K) (2,4) (1,9) | K, 4, 9 |
| 5 5 5 2 2 | (3,5) (2,2) | 5, 2 |
| Q J 9 6 3 | all count 1 | Q, J, 9, 6, 3 |

That handles two pair (top pair, then low pair, then the last card), full houses (the three, then the two), and
flushes and high cards (top card down). The counts also tell you the category. That's the `shape` in the code.

## The code

```python
from collections import Counter

RANKS = '23456789TJQKA'

def hand_key(cards):
    """cards: five strings like 'KH' or 'TS'. Returns a tuple; higher is better."""
    values = sorted((RANKS.index(c[0]) + 2 for c in cards), reverse=True)
    suits = {c[1] for c in cards}
    counts = Counter(values)
    groups = sorted(counts.items(), key=lambda kv: (kv[1], kv[0]), reverse=True)
    shape = tuple(n for _, n in groups)          # e.g. (3, 2) for a full house
    ordered = [v for v, _ in groups]

    if values == [14, 5, 4, 3, 2]:               # the "wheel": ace plays low
        values = ordered = [5, 4, 3, 2, 1]

    flush = len(suits) == 1
    straight = len(counts) == 5 and values[0] - values[4] == 4

    if straight and flush:   category = 8
    elif shape == (4, 1):    category = 7
    elif shape == (3, 2):    category = 6
    elif flush:              category = 5
    elif straight:           category = 4
    elif shape == (3, 1, 1): category = 3
    elif shape == (2, 2, 1): category = 2
    elif shape[0] == 2:      category = 1
    else:                    category = 0
    return (category, tuple(ordered))

def player_one_wins(hand1, hand2):
    return hand_key(hand1) > hand_key(hand2)
```

There's one special case. In A-2-3-4-5, the ace counts as a 1, so that straight ranks below 6-high.

## Testing

Bugs hide in the ties, so most of my tests are ties:

```python
def k(s):
    return hand_key(s.split())

assert k('KH KD 4S 4C 9H') > k('QH QD JS JC AH')   # higher top pair wins two pair
assert k('5S 5D 5C 2H 2D') > k('4S 4D 4C AH AD')   # full house: the three decides
assert k('9S 9D AC 7H 2D') > k('9H 9C KS QH JD')   # same pair: the other cards decide
assert k('AS 2D 3C 4H 5D') < k('2S 3D 4C 5H 6D')   # A-5 is the lowest straight
assert k('2H 3H 4H 5H 7H') > k('AS KD QC JH 9D')   # any flush beats high card
```

One of my first tests was wrong. I thought `9 9 3 7 2` should beat `9 9 3 6 A`, and forgot that the ace decides
it. The code was right and I wasn't. That's a good reason to write tests from the rules, not from memory.

## Where else this shows up

I use this "make a key that sorts right" trick all the time, far from card games. Sorting search results by tier,
then date. Picking a design by whether it meets spec, then cost, then weight. Sorting version numbers. It swaps a
mess of `if` branches for one function you can test on its own. And since `sorted`, `max` and `min` all take a
`key=`, you can sort a whole table of hands with it too.

*Based on a shorter note on [my personal blog](https://www.jacobmiske.com/2021/04/poker-solver.html).*
