import argparse
import json
import random
from collections import defaultdict
from pathlib import Path


class CharNGramLanguageModel:
    def __init__(self, order=4):
        if order < 1:
            raise ValueError("order must be at least 1")
        self.order = order
        self.transitions = defaultdict(lambda: defaultdict(int))
        self.starts = []

    def train(self, text):
        cleaned = " ".join(text.split())
        if len(cleaned) <= self.order:
            raise ValueError("training text must be longer than the model order")

        self.starts = [
            cleaned[index : index + self.order]
            for index in range(0, len(cleaned) - self.order)
            if index == 0 or cleaned[index - 1] in ".!?"
        ]

        if not self.starts:
            self.starts = [cleaned[: self.order]]

        for index in range(len(cleaned) - self.order):
            context = cleaned[index : index + self.order]
            next_char = cleaned[index + self.order]
            self.transitions[context][next_char] += 1

    def generate(self, length=500, seed=None):
        if not self.transitions:
            raise ValueError("model has not been trained")

        if seed:
            current = self._context_from_seed(seed)
            output = seed
        else:
            current = random.choice(self.starts)
            output = current

        while len(output) < length:
            choices = self.transitions.get(current)
            if not choices:
                current = random.choice(self.starts)
                output += " " + current
                continue

            next_char = weighted_choice(choices)
            output += next_char
            current = (current + next_char)[-self.order :]

        return output[:length]

    def _context_from_seed(self, seed):
        seed_context = seed[-self.order :].rjust(self.order)
        if seed_context in self.transitions:
            return seed_context

        matches = [
            context
            for context in self.transitions
            if context.lower().startswith(seed[-1:].lower())
        ]
        return random.choice(matches) if matches else random.choice(self.starts)

    def to_dict(self):
        return {
            "order": self.order,
            "starts": self.starts,
            "transitions": {
                context: dict(counts) for context, counts in self.transitions.items()
            },
        }

    @classmethod
    def from_dict(cls, data):
        model = cls(order=data["order"])
        model.starts = data["starts"]
        for context, counts in data["transitions"].items():
            model.transitions[context].update(counts)
        return model


def weighted_choice(counts):
    total = sum(counts.values())
    target = random.randint(1, total)
    running = 0

    for item, count in counts.items():
        running += count
        if running >= target:
            return item

    raise RuntimeError("weighted choice failed")


def train_command(args):
    text = Path(args.input).read_text(encoding="utf-8")
    model = CharNGramLanguageModel(order=args.order)
    model.train(text)

    Path(args.output).write_text(
        json.dumps(model.to_dict(), indent=2),
        encoding="utf-8",
    )
    print(f"Saved model to {args.output}")


def generate_command(args):
    data = json.loads(Path(args.model).read_text(encoding="utf-8"))
    model = CharNGramLanguageModel.from_dict(data)
    print(model.generate(length=args.length, seed=args.seed))


def build_parser():
    parser = argparse.ArgumentParser(description="Train and run a tiny language model.")
    subparsers = parser.add_subparsers(required=True)

    train_parser = subparsers.add_parser("train", help="Train a model from text.")
    train_parser.add_argument("--input", required=True, help="Training text file.")
    train_parser.add_argument("--output", default="model.json", help="Model output file.")
    train_parser.add_argument("--order", type=int, default=4, help="N-gram context size.")
    train_parser.set_defaults(func=train_command)

    generate_parser = subparsers.add_parser("generate", help="Generate text.")
    generate_parser.add_argument("--model", default="model.json", help="Saved model file.")
    generate_parser.add_argument("--length", type=int, default=500, help="Output length.")
    generate_parser.add_argument("--seed", default=None, help="Optional starting text.")
    generate_parser.set_defaults(func=generate_command)

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
