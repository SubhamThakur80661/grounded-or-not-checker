# Grounded or not

A tiny Python CLI that compares each sentence in an AI answer with reference policy text. It uses only Python's standard library.

## Run

```bash
python grounded_or_not.py --reference examples/policy.txt --answer examples/supported.txt
```

Edit the files in `examples/` to try the supported, unsupported, and in-between cases.

## How it works

The checker splits the answer at sentence punctuation and line breaks, removes a small set of common words, then measures the fraction of claim keywords found in the reference. It also checks that any numbers in a claim appear in the reference. High overlap is **supported**, low overlap or a missing number is **unsupported**, and overlap in between is **in-between**. The rules and thresholds are fixed and deterministic.

Run the example tests with `python -m unittest`.

## Limitation

Word overlap cannot understand meaning: a claim can use similar words while reversing or misrepresenting what the policy says.
