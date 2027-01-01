# KraftBox

**Don’t waste a training run.** KraftBox aims to help beginners decide whether to fine-tune a model, and to check that the result is really better.

> **Status:** early development. Today there is only a small training data checker.

## The problem

Fine-tuning takes time and computing power. It is easy to train on bad data, train when a better prompt would do, or end up with a model that is worse at some things.

## What works today

`check.py` counts good, repeated and bad examples in your training data.

## What’s planned

- [ ] Advise: better prompt, RAG (looking up your documents) or fine-tuning?
- [ ] Compare the old and new model on the same test questions
- [ ] Train using an existing engine such as Unsloth
- [ ] Estimate time, memory and cost before training
- [ ] A simple web screen

## Try it

You need Python 3.

1. Put `check.py` in a folder.
2. In the same folder, create `data.jsonl` with one example per line:

       {"question": "What is KraftBox?", "answer": "A tool that helps you avoid wasted training."}

3. Run:

       python check.py

You will see something like `Good: 1 Repeated: 0 Bad: 0`.

## Contributing

Ideas and bug reports are welcome. Please open an issue and say what you were trying to do.

## License

See [LICENSE](LICENSE).
