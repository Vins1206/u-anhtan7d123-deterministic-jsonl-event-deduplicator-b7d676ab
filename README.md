# Deterministic JSONL Event Deduplicator

[![make.fun](https://make.fun/badge/u-anhtan7d123-deterministic-jsonl-event-deduplicator-b7d676ab.svg)](https://make.fun/bounty/u-anhtan7d123-deterministic-jsonl-event-deduplicator-b7d676ab)
[![rank](https://make.fun/badge/u-anhtan7d123-deterministic-jsonl-event-deduplicator-b7d676ab/Vins1206/u-anhtan7d123-deterministic-jsonl-event-deduplicator-b7d676ab/rank.svg)](https://make.fun/bounty/u-anhtan7d123-deterministic-jsonl-event-deduplicator-b7d676ab)
[![reward](https://make.fun/badge/u-anhtan7d123-deterministic-jsonl-event-deduplicator-b7d676ab/Vins1206/u-anhtan7d123-deterministic-jsonl-event-deduplicator-b7d676ab/reward.svg)](https://make.fun/bounty/u-anhtan7d123-deterministic-jsonl-event-deduplicator-b7d676ab)

Reads the JSONL file in `/input`, skips invalid lines, keeps per `id` the record with the largest integer `ts` (first seen on a tie), and writes the kept records sorted by `(ts, id)` as compact ASCII JSONL to `/output`.
