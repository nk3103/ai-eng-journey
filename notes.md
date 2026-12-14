# Eval notes

## Run 1: 73.7% category accuracy (14 of 19)

### What the misses show

| Review | Expected | Model said | Verdict |
|---|---|---|---|
| Boss too hard | other | bug | Fuzzy category |
| Update nagging, "Malware" | other | bug | Fuzzy category |
| Takes too much space | other | bug | Fuzzy category |
| Can't play own ROM | bug | feature_request | Debatable label |
| "Perfect", but confused | praise | other | Mixed review |

### Main finding

The model treats every complaint as a bug. Three of the five misses are
complaints about things that work as designed (difficulty, update prompts,
storage size), and the model filed all three under `bug`.

That's a gap in the prompt rather than a flaw in the model. The system prompt
lists the category names and never defines them. "Bug" could reasonably mean
"anything the user is unhappy about", and that's how the model read it.

### The other two misses

- **The ROM review** could be either label. No prompt fixes a label that two
  people would disagree on.
- **The "Perfect" review** has two sentiments, and the prompt gives no rule
  for which one wins.

Four of the five misses were on reviews flagged as debatable during labelling,
which confirms that the difficulty lies in the definitions.

### Next steps

- Define each category in the system prompt.
- Add a rule for complaints that aren't bugs.
- Add a rule for mixed reviews.
- Re-run the eval and compare.