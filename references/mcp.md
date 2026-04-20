# web2wave MCP Server

## Overview

The web2wave Model Context Protocol (MCP) server lets AI tools (Claude Desktop/Code, Cursor, Windsurf) interact with the web2wave API and docs natively.

**Server URL:** `https://docs.web2wave.com/mcp`

## When to Use MCP vs REST

| Scenario | Use |
|----------|-----|
| Configured in your AI tool | MCP (Claude calls it directly) |
| Calling from a script / CI | REST API (`scripts/import.py`) |
| Skill runs inside Claude with MCP available | MCP first, REST fallback |

## Configuration

### Claude Code

Add via CLI:
```bash
claude mcp add --transport http web2wave https://docs.web2wave.com/mcp
```

Or edit `~/.claude/settings.json`:
```json
{
  "mcpServers": {
    "web2wave": {
      "url": "https://docs.web2wave.com/mcp"
    }
  }
}
```

### Claude Desktop

`~/Library/Application Support/Claude/claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "web2wave": { "url": "https://docs.web2wave.com/mcp" }
  }
}
```

### Cursor

`~/.cursor/mcp.json`:
```json
{
  "mcpServers": {
    "web2wave": { "url": "https://docs.web2wave.com/mcp" }
  }
}
```

## What MCP Provides

- Live access to web2wave API docs
- Semantic search over reference material
- Helper for understanding schemas and endpoints

## Auth

If the MCP server requires auth, the client auto-forwards headers. Set the `W2W_API_KEY` env var or the tool's header config — consult your MCP client's docs.

## Testing

1. Restart the AI tool after editing the config.
2. Ask: *"Use the web2wave MCP to list my quizzes"*.
3. If MCP isn't responding, fall back to `scripts/import.py` (REST).
