# Antigravity compatibility matrix

December 13, 2026. Grounds: [Google Agent skills](https://antigravity.google/docs/skills/) and [Build plugins](https://antigravity.google/docs/build-plugins/). Limits were measured separately as UTF-8 bytes and lines.

| Surface | Criterion | Result |
|---|---|---|
| Header | Name at most 64 characters, description at most 1,024 characters, match with the directory name | Passed on all five. The longest description is 943 characters. |
| Preload | 24,000 bytes after YAML | The largest body is 22,559 bytes. The smallest remaining headroom is 1,441 bytes. |
| Activation | 800 lines or 46,080 bytes in one read. The portability recommendation is under 500 lines. | Entries are 208–271 lines. Long support files may require partial reads. |
| Plugin | Name, version, logo, command paths, header and body warnings | 1.5.30 strict validation passed on the extracted ZIP. |
| Standalone install | Project and user scope, single skill | Passed with the ZIP extracted into temporary directories. Live discovery must be tested separately. |
| App and IDE | Activation, access permissions and output quality | Not measured. The protocol below must be followed. |

## Repeat

```bash
agy --version
agy plugin validate --strict ./plugin-build/academic-research-skills
```

In every acceptance run, record the client version, the model, the scope, the language and the time. Enable only one distribution in a clean project. Check the five names in a new session. For comparison, first record a run without the plugin on the same model. Run the [prompts](../tools/evals/trigger-set.json) in independent sessions. Do not show the expected response to the model. Do not count a name declaration as sufficient on its own; record the loaded entry and the referenced protocol. Mark an unobservable routing separately.

Continue with the [evaluation guide](../tools/evals/RUNBOOK.md) and the [ethics scenarios](ethics-v12.md). Try the write audit inside a temporary project. Do not use a real manuscript, an institutional key or personal data. Give separate verdicts for model behavior and distribution validation.
