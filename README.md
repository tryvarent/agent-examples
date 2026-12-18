# Varent Agent Examples

Executable integration examples for [Veritas](https://github.com/tryvarent/veritas). These demonstrate existing read-only capabilities without a model API key or wallet. They do not implement independent trading agents.

## 1. Replay the recorded report offline

```sh
python -m examples.consume fixtures/robinhood-agreement.json
python -m unittest discover -s tests -v
```

The sample is a historical Robinhood report, not a live result. The consumer illustrates conservative reporting after obtaining a trusted or independently verified report. For full external report validation, use [evidence-spec](https://github.com/tryvarent/evidence-spec); a digest does not authenticate the issuer.

## 2. Native Hermes command

```sh
python -m examples.hermes_command 0x5ecd1bf04295e885f9b18b8dbaf8050dfc7cad6a81f62d5a56d1b4cf6759dfa4
```

This prints the exact slash command to run in your own Hermes installation with the Veritas plugin installed. The script does not start Hermes or require an LLM.

## 3. Live MCP client

```sh
git clone https://github.com/tryvarent/veritas.git ../veritas
python -m pip install -r requirements.txt
python -m examples.mcp_client --server ../veritas/mcp_server.py 0x5ecd1bf04295e885f9b18b8dbaf8050dfc7cad6a81f62d5a56d1b4cf6759dfa4 --chain robinhood
```

Use a trusted checkout of Veritas. The example launches the MCP process, initializes a session, calls its actual tool explicitly with Robinhood and prints the report. Add `--summary` to show conservative receipt evidence rather than all observations. Network access and public RPC availability are required. No execution, signing, wallet access or finality/bridge guarantees are part of the example.

Independent educational reference implementation. Not an official Robinhood or Nous Research service.
