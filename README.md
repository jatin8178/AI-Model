# Tiny AI Language Model

This project is a small, dependency-free AI text generator written in Python.
It trains a character-level n-gram language model from a text file and then
generates new text in a similar style.

It also includes `index.html`, a browser version that works without installing
Python, Node.js, or any packages. The browser version also includes a safe
calculator keypad with step-by-step output, photo and video uploads with preview and
an ask bar for file details, a photo and video prompt generator with detailed
plans, liquid visual styling, expanded seed controls, and a question and answer
mode with assistant-style, direct, summary, and step-by-step responses.

## Files

- `index.html` - browser-based model trainer, generator, calculator, media uploader, visual prompt generator, and question-answer mode
- `language_model.py` - model training and text generation code
- `sample_corpus.txt` - starter training text
- `model.json` - saved model file, created after training

## Run in Browser

Open `index.html` in your browser, press **Train Model**, then press
**Generate**. Use **Calculation** for typed or button-based math expressions, **Photo & Video
Upload** to preview local media and ask about file names, sizes, and counts,
**Photo & Video Generator** for detailed visual prompts and storyboards, and
**Question & Answer Mode** to create local answers from training text, generated
text, or both. Use the seed options to quickly start generation from presets,
training text, or a random corpus phrase.

## Requirements

- Python 3.9 or newer

## Train

```powershell
python language_model.py train --input sample_corpus.txt --output model.json --order 4
```

## Generate Text

```powershell
python language_model.py generate --model model.json --length 500 --seed "AI"
```

Try changing `--order`, `--length`, or `--seed` to get different results.
Higher order values copy the training style more closely, while lower values
create more random text.
