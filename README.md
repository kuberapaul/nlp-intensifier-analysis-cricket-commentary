# NLP Intensifier Analysis – Cricket Commentary

## Project Overview
This project investigates the functional distribution of the adverb *absolutely* 
in ESPNCricinfo cricket commentary, examining whether it operates as an emphatic 
amplifier (e.g. "absolutely brilliant") or a literal intensifier 
(e.g. "absolutely no movement") across 80 naturally occurring instances.

## Research Question
To what extent does the adverb *absolutely* function as an emphatic amplifier 
rather than a literal intensifier in ESPNCricinfo cricket commentary, and what 
syntactic environments condition each use?

## Repository Contents
- `cricket_absolutely_dataset.csv` — 80 classified instances of *absolutely* 
  extracted from ESPNCricinfo ball-by-ball commentary (IPL/ODI/Test, 2022–2024)
- `spc4004_assessment3_code.py` — Python script to load, process, and summarise 
  the dataset with classification breakdown

## Dataset
- Source: ESPNCricinfo ball-by-ball commentary
- Corpus: IPL, ODI, and Test matches (2022–2024)
- Size: 80 instances
- Classifications: Emphatic | Literal | Ambiguous

## Results Summary
| Classification | Count | Percentage |
|----------------|-------|------------|
| Emphatic       | 52    | 65%        |
| Literal        | 23    | 28.75%     |
| Ambiguous      | 5     | 6.25%      |

## References
Paradis, Carita. *Degree Modifiers of Adjectives in Spoken British English*. 
Lund University Press, 1997.

Buchstaller, Isabelle, and Elizabeth Closs Traugott. "The Lady Was Al-Absolutely 
Incensed." *English Language and Linguistics*, vol. 10, no. 2, 2006, pp. 345–370.
