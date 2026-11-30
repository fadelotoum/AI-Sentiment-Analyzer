# AI Sentiment Analyzer

## Project Overview
An individual academic project for the Special Topics in Artificial Intelligence course.

## Description
A Python-based rule-based sentiment analysis application that classifies English text as Positive, Negative, or Neutral.

## Features
- Text preprocessing using regular expressions.
- Positive and negative keyword detection.
- Sentiment score calculation.
- Automated unit testing.
- No external Python dependencies.

## Algorithm
The application calculates a sentiment score by subtracting the number of negative words from the number of positive words.

## Requirements
Python 3 and Git.

## Usage
Run:
    python3 src/main.py

## Testing
Run:
    python3 -m unittest discover -s tests -v

All three initial unit tests passed successfully.

## Git and GitHub
The project demonstrates Git initialization, branching, commits, merging, rebasing, and remote repository management.

## Limitations
The algorithm uses a fixed English vocabulary and does not fully understand context, sarcasm, or negation.

## AI Assistance
ChatGPT was used to assist with code development, Git commands, troubleshooting, and documentation.
