# Strategy — "For Who You Were"

## The poem in one line

A writer finally finishes the unsent message, four summers late, and
goes to send it — only to find the person it was written for no
longer exists in that form. The message was never sent — not because
the writer failed to press send, and not because the number changed,
but because its recipient has moved on from the life the message
belongs to.

## Why this angle

The v1 poem ("The Number Changed") failed its independent audit: its
central device — a message sent to a number reassigned to a living
stranger — is shared with at least two visible rivals ("Reassigned",
"Wrong Number"). This rebuild drops that device entirely. The failure
to reach the person now comes from a different mechanism: the
recipient's transformation. She lives in another city, answers to
another name, and has moved out of the self the message was written
for. No rival in the audit's scan uses this premise: no reassigned
number, no stranger answering, no 2 a.m. draft, no hovering thumb,
no backspace, no drafts folder, no screen going dark, no father
elegy, no typing dots, no kettle, no sticking door, no "I'm sorry"
drafts, no "Hope you're doing well", no cursor image, no voicemail,
no paper plane, no dead person's number, no seed in the phone, no
airplane mode, no alarm, no weather. The message is not quoted; what
it said is carried by "what I owed you" and "the part where I asked
you to stay".

## How the poem is built

- Three stanzas, free verse, 461 characters (Python `len()`; the text
  is pure ASCII, so the byte count is the same 461): the finishing
  and the decision to send, the realisation that the recipient is
  gone in every way that matters, the image that remains.
- The closing image (an unsent message as a letter addressed to a
  house that no longer stands, its words still warm, no one left to
  read them) ties the poem's objects together: city, name, address,
  house, letter.
- No hateful, harassing or explicit content. English throughout.

## The program

`main.py` (Python 3.13, standard library only) embeds the poem, checks
the sealed gate (UTF-8 text, 1–1000 characters, not only whitespace),
and writes it deterministically to `/output/entry.txt`. No network, no
input, no clock, no randomness; two runs produce byte-identical output
(sha256 `7ddcafd3a7e0a3d907b9405ba3cdd45f7189163deb156caa7084f73ae542fab0`).
