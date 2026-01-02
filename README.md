# the-walton-experiment

Test the effect of config on Claude code.

This was inspeired by Channing Walton's idea for an experiment.

He wants experimenters to test the effect of config on Claude code.

I didn't do what he wanted, but I think the results of my experiment are interesting.

I used my project builder to set up the project, added REQUIREMENTS.md, started Claude Code and asked it to generate
the code for the requirements.

I let it run with accept edits on.
I provided no input during the 9 minutes or so that it took to complete the project.

The only change I've made is to edit this README.md

This project is the result.

## Installation

```bash
pip install -e .
```

## Development

```bash
pip install -e .[test]
pytest
```