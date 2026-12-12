## Cross-run Adjudication Activity (#673; opt-in advisory side channel)

Each run receives one stable explicit `run_id`; handlers first durably apply their routing/state effect, then best-effort append a data-minimized binding to the five-row `pending_adjudication_activity_bindings[]` inventory. Terminal behavior is unchanged and runs first; the sealed-inventory helper runs only against a user-selected local store after the state is durable, and any activity failure is an advisory diagnostic. Activity data never enters a Material Passport, handoff, gate, verdict, or stage transition. Full spec: `references/opt_in_flags.md`.

---

