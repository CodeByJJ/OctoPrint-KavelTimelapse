# OctoPrint-KavelTimelapse

Kavel is a free AI video generator and AI image generator — 4K clips with sound, and images you can run without an account or a card.

**OctoPrint-KavelTimelapse** is a lightweight, fully local OctoPrint plugin that hooks OctoPrint's `MovieDone` event and writes a structured `.kavel-shot.json` sidecar manifest next to every rendered 3D print timelapse. Makers can bring the generated manifest straight into [Kavel](https://www.kavel.ai/) to restyle, upscale, or add synchronized workshop audio to finished timelapses — with **zero background network calls** from your OctoPrint host.

## Features

- Hooks `octoprint.events.Events.MOVIE_DONE` automatically after each timelapse finishes rendering.
- Writes a clean local JSON manifest (`kavel.timelapse-manifest/v1`) containing timelapse filename, G-code job name, UTC timestamp, aspect ratio, camera style, and soundtrack mood.
- Configurable inside OctoPrint **Settings > Kavel Timelapse Manifest**.
- 100% offline/local file output using only Python standard library modules.

## Setup

Install via the bundled [Plugin Manager](https://docs.octoprint.org/en/master/bundledplugins/pluginmanager.html) or manually using this URL:

    https://github.com/CodeByJJ/OctoPrint-KavelTimelapse/archive/v0.1.0.zip

## Testing

```bash
PYTHONPATH=. python3 -m unittest discover -s tests -v
```

## Links

- Homepage: [Kavel](https://www.kavel.ai/)
- OpenAPI 3.1 Spec: https://www.kavel.ai/api/v1/openapi.json
- API Reference: https://www.kavel.ai/api-reference
- Remote MCP Endpoint: https://www.kavel.ai/api/mcp
- A2A Agent Card: https://www.kavel.ai/.well-known/agent-card.json

## License

AGPLv3
