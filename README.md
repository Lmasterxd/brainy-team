# Brainy Team

A tiny, dependency-free Python library for orchestrating tasks across named AI-agent workers.

- Assign tasks to workers, track status, collect results
- No network, no telemetry, no external dependencies
- Built for local-first agent setups

## Usage

```python
from brainy_team import Team

team = Team()
team.add_worker("Alex")
task = team.assign("Write the docs", "Alex")
team.complete(task, "Docs written")
print(team.summary())
```

## Tests

```bash
python -m pytest tests/
```

## License

MIT
