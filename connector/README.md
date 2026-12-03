# Ryze AI connector

This Claude Code plugin adds Ryze AI's hosted MCP server as `ryze`. Claude can pull Microsoft Ads campaign performance, conversion goals, keywords, and search terms within the last 180 days. Connect Google Ads as well to compare imported campaigns. Use exports for import history and any fields the connector omits.

## Install

After adding this project's marketplace, run the following command at the Claude Code prompt.

```text
/plugin install ryze-connector@microsoft-ads-mcp
```

In Claude.ai or Claude Desktop, go to **Settings → Connectors → Add custom connector** and enter `https://connector.get-ryze.ai/mcp`. Connect Microsoft Ads in Ryze and start a new chat. [Ryze setup guide](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-microsoft-ads-mcp&utm_content=connector_readme_claude)

## Permissions

Set write and delete tools to **Needs approval**. Each skill lists the changes it can make after you confirm the exact campaign, setting, or ad group's list. The import check leaves imports, schedules, and activation to you. [Ryze permissions](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-microsoft-ads-mcp&utm_content=connector_readme_permissions)

To remove the Claude Code plugin, run `/plugin uninstall ryze-connector@microsoft-ads-mcp`.
