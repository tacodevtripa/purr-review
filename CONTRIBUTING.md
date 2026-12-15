# Contributing

Everything here is meant to be modified. You do not need permission to fork, remix or reuse it in your own work (MIT licence).

## Sharing an improvement

1. Fork the repo and make your change in `plugins/<plugin>/`.
2. If you change a script, add or update its test in `plugins/<plugin>/tests/` and run them (each plugin's README has the command).
3. Check the plugin still loads: `claude plugin validate plugins/<plugin>`.
4. Open a pull request saying what you changed and what you used it for. A screenshot or short clip helps.

## Adding a new plugin

Put it in `plugins/<name>/` with its own `.claude-plugin/plugin.json`, `README.md` and skills, then add it to `.claude-plugin/marketplace.json` and to the table in the root README.

## Ideas and bugs

Open an issue. Tell us what you tried, what you expected and what happened.
