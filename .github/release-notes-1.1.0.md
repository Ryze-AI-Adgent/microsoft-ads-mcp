# Microsoft Ads Claude skills 1.1.0

- Five skills cover Search audits, Google Ads imports, exact negatives, monthly budgets, and bid strategies.
- The skills work from exports. Connect Ryze so Claude can pull campaign data, conversion goals, keywords, and search terms.
- **No change on its own.** Confirm each supported pause, budget change, bidding target, or group of exact negatives before Claude applies it.
- Schedule read-only checks when the Ryze connector is available to the task.
- See [Examples](../examples/README.md) for all five sample runs.

## Update

- **Claude Code.** Run `/plugin marketplace update microsoft-ads-mcp`, update the plugin in `/plugin`, and run `/reload-plugins`.
- **Claude.ai or Claude Desktop.** Upload each updated skill ZIP.
- **Gemini CLI.** Run `gemini extensions update microsoft-ads-mcp`.

[Connect Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=release&utm_campaign=ryze-ai-agent-microsoft-ads-mcp&utm_content=release_notes_1_1_0)
