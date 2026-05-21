# Lexical and Stylistic Analysis of *Alice’s Adventures in Wonderland*

**Texts analyzed:**  
- *Down the Rabbit Hole* (Chapter 1)  
- *A Mad Tea Party* (Chapter 7)

This is my first Python/NLP project, created as part of my transition from linguistics to computational linguistics. As a linguist, I am interested in how quantitative methods can reveal structural and stylistic patterns in texts. Although this initial project uses a literary source, my broader interest lies in linguistic analysis of diverse text types, including online articles, forums, and other forms of user‑generated content.

---

## Project Overview

The goal of this project was to implement core text‑processing techniques from scratch and compare two chapters of *Alice’s Adventures in Wonderland* in terms of:

- **Lexical Diversity (Type–Token Ratio)**  
- **Rare Words** (words occurring only once)  
- **Said Count** (frequency of the verb *said*)  
- **Quote Count** (number of quotation marks)  
- **Dialogue Density**  
  - Said Density (per 1000 words)  
  - Quote Density (per 1000 words)

The combination of *said count* and *quote count* was used to estimate the amount of dialogue in each chapter, while *rare words* and *lexical diversity* were used to explore vocabulary richness.

---

## Methodology

The preprocessing pipeline included:

- text normalization (lowercasing, removal of punctuation)  
- tokenization  
- stop‑word filtering  
- manual frequency counts  
- calculation of lexical metrics  

All metrics were computed on the cleaned corpus to ensure comparability between chapters.  
The analysis was implemented using Python, regular expressions, and basic data structures.

---

## Results (Summary Table)

| Metric | Down the Rabbit Hole | A Mad Tea Party |
|--------|-----------------------|------------------|
| Lexical Diversity | 0.52 | 0.44 |
| Rare Words | 328 | 306 |
| Said Count | 8 | 59 |
| Quote Count | 78 | 296 |
| Said Density (per 1000 words) | 8.20 | 53.64 |
| Quote Density (per 1000 words) | 79.92 | 269.09 |

---

## Interpretation

Preliminary results suggest that *A Mad Tea Party* contains a higher proportion of dialogue, reflected in both the quote count and the frequency of “said”.  
In contrast, *Down the Rabbit Hole* shows slightly higher lexical diversity and a larger number of rare words, indicating a more descriptive narrative style.

These differences align with the narrative function of each chapter:  
- Chapter 1 introduces the fictional world,  
- Chapter 7 is driven primarily by character interaction.

---

## Future Work

Planned extensions include:

- adding visualizations (frequency plots, rare‑word distributions)  
- comparing additional chapters  
- experimenting with part‑of‑speech tagging  
- exploring sentiment or stylistic classification  
- applying the same methods to non‑literary texts (articles, forums, user‑generated content)

---

## Code

The full Python code for this analysis is available in:

- `rabbit_hole_analysis.py`  
- `mad_tea_party_analysis.py`

---

## Data

If you wish to make the project fully reproducible, you can also upload:

- `down_the_rabbit_hole.txt`  
- `mad_tea_party.txt`

---

