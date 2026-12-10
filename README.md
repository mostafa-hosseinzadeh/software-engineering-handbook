# Software Engineering Handbook

A single set of software engineering guidelines for **humans and AI agents alike**. There is no separate edition for agents: everyone who changes code reads, applies and is reviewed against the same rules.

## Read the handbook

- Current version: [`docs/v0.2.0/`](docs/v0.2.0/README.md)
- All versions: [`docs/index.md`](docs/index.md)
- Changes: [`docs/CHANGELOG.md`](docs/CHANGELOG.md)

Handbook versions live side by side under `docs/vX.Y.Z/`, so a project can pin the version it follows and upgrade deliberately.

## Using it in a project

1. Copy [`handbook.settings.example.json`](docs/v0.2.0/handbook.settings.example.json) to `handbook.settings.json` in the root of your project and adjust the tradeoffs (URL style and length, allowed HTTP methods, documentation location and languages, code comments). See [Project settings](docs/v0.2.0/settings.md) for every option.
2. Point both your contributors and your agents at the same version, for example in the project's `CONTRIBUTING.md` and `AGENTS.md`:

```text
Follow the Software Engineering Handbook v0.2.0 with the settings in handbook.settings.json:
https://mostafa-hosseinzadeh.github.io/software-engineering-handbook/v0.2.0/
```

## GitHub Pages

A GitHub Actions workflow publishes `docs/` to GitHub Pages on every push to `main`.

## License

[MIT](LICENSE)
