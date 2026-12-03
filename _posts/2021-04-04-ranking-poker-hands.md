---
layout: post
title: "Ranking Poker Hands with One Sort Key"
date: 2021-04-04 09:00:00 -0400
categories: code python
description: Comparing two five-card poker hands, tiebreakers included, by mapping each hand to a tuple that Python compares for you.
---

Project Euler's problem 54 asks you to decide the winner of a long list of five-card poker hands. Deciding *which
category* a hand falls in (pair, flush, full house and so on) is the easy part. The hard part is the tiebreakers:
two pairs against two pairs, or a flush against a flush, where the winner depends on comparing cards in a specific
order.

My first instinct was to write a branch for each kind of tie. That gets long quickly and is easy to get wrong. A
better approach is to turn each hand into a **sort key**, a tuple that compares correctly with plain `>`. All the
tiebreaker logic then lives in how the tuple is built.

(In the spirit of Project Euler, this post shows the method, not the answer.)

## The idea

Give each hand a key of the form `(category, ranks_in_tiebreak_order)`:

- `category` is an integer from 0 (high card) to 8 (straight flush).
- `ranks_in_tiebreak_order` lists the card values in the order poker compares them.

Python compares tuples element by element, so the category decides first. Only when the categories match does it
move on to the ranks.

The key observation is that the tiebreak order for every category is the same rule: **sort the distinct values by
how many times they appear, then by value, both descending.**

| Hand | Groups by (count, value) | Tiebreak order |
|---|---|---|
| K K 4 4 9 | (2,K) (2,4) (1,9) | K, 4, 9 |
| 5 5 5 2 2 | (3,5) (2,2) | 5, 2 |
| Q J 9 6 3 | all count 1 | Q, J, 9, 6, 3 |

That ordering works for two pair (higher pair, then lower pair, then kicker), full houses (triple, then pair),
flushes and high cards (highest card down). The counts also identify the category on their own, as the
`shape` tuple below shows.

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

The only special case is the ace-low straight (A-2-3-4-5), where the ace has to count as 1. It is ranked below a
6-high straight.

## Testing

Tiebreakers are where bugs hide, so the tests should mostly be ties:

```python
def k(s):
    return hand_key(s.split())

assert k('KH KD 4S 4C 9H') > k('QH QD JS JC AH')   # higher top pair wins two pair
assert k('5S 5D 5C 2H 2D') > k('4S 4D 4C AH AD')   # full house: the triple decides
assert k('9S 9D AC 7H 2D') > k('9H 9C KS QH JD')   # same pair: kickers decide
assert k('AS 2D 3C 4H 5D') < k('2S 3D 4C 5H 6D')   # the wheel is the lowest straight
assert k('2H 3H 4H 5H 7H') > k('AS KD QC JH 9D')   # any flush beats high card
```

One of my own first test cases was wrong. I expected `9 9 3 7 2` to beat `9 9 3 6 A`, and forgot that the ace
kicker decides it. The key function was right and my intuition was not, which is a good argument for writing tests
from the rules rather than from memory.

## Why this pattern is worth knowing

"Map each item to a key that sorts correctly" comes up constantly outside card games:

- Ranking search results by (relevance tier, date).
- Choosing a design candidate by (meets requirements, cost, mass).
- Sorting version strings by their numeric parts.

It replaces a thicket of comparison branches with one function that can be tested on its own. And because Python's
`sorted`, `max` and `min` all accept a `key=` argument, the same function can also sort a whole table of hands.

*Adapted from a shorter note on [my personal blog](https://www.jacobmiske.com/2021/04/poker-solver.html).*
