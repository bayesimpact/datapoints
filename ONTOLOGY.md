# Ontology

A small shared vocabulary to read very different sources together, in any country.

## Concepts

| Concept | French | What it is | Example |
|---|---|---|---|
| **Need** | Besoin | What a person is trying to obtain, in everyday words | Eat, find housing, receive an income |
| **Signal** | Signal | A trace left by that need. It has a type and a unit | A search, an account, a message, a survey answer |
| **Channel** | Canal | How the person tried to reach help | Desk, phone, online, mail |
| **Obstacle** | Obstacle | What stands in the way | No reply, a document to prove again, an empty result |
| **Feeling** | Ressenti | How the person rates the experience, chosen by them | Positive, neutral, negative |
| **Help** | Aide | Who or what moved things forward | Someone guides, a file is corrected |
| **Outcome** | Issue | How the account ends | The service replies, the person finds a way |

Every signal also has a **place** and a **period**.

## Needs

| Code | Need | French |
|---|---|---|
| `food` | Eat | Se nourrir |
| `housing` | Find or keep housing, shelter | Se loger, s'abriter |
| `health` | Get care and be covered | Se soigner |
| `work` | Work and train | Travailler, se former |
| `income` | Receive what one is entitled to | Percevoir ses droits |
| `papers` | Have valid papers | Avoir ses papiers |
| `daily` | Wash, dress, get around | Se laver, s'habiller, se déplacer |
| `support` | Be supported, understand, learn the language | Être accompagné |

Each edition maps its sources to these codes in `data/correspondances.csv`. The table is meant to be argued with: change a line, rerun the notebook, see what moves.

## Choices we made

- **Start from the need, then the service.** Administrations change names and scope. The need to eat does not.
- **Never add up signals of different types.** A search, an account and a survey answer have different units. We put them side by side and compare shares within each source.
- **One main need per category.** It keeps the reading simple. It also hides overlaps: housing benefit is about housing and about income.
- **Keep the original category.** The source's own label always stays next to our code.
- **Keep "unknown" visible.** When an account does not say what helped, we count it as such.

## What it leaves out

Categories flatten people. A single account can hold a divorce, a debt and a child to look after. This vocabulary helps count and compare. It does not describe anyone.

It also misses whoever left no trace: people who did not search, did not write, or gave up earlier.
