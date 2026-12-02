# Loss register: skills/hroshi

| Donor | Block | Outcome | Where | Reason / what was cut |
|---|---|---|---|---|
| `vx/break-even-analyzer` | break-even analyzer | partly kept | references/break-even.md | category/difficulty/works-with metadata line and the "Part of Vexlo Toolbox / free report" promo line dropped (S-META, promo); tagline kept |
| `vx/break-even-analyzer` | the problem | kept | references/break-even.md | — |
| `vx/break-even-analyzer` | the prompt | kept | references/break-even.md | — |
| `vx/break-even-analyzer` | how to use it | kept | references/break-even.md | — |
| `vx/break-even-analyzer` | example | kept | references/break-even.md | generalised: "4-chair salon in Barrie" → "a business with 4 workplaces"; "two salaried stylists" → "two salaried employees"; "product and card fees" → "materials and card fees"; "across 4 chairs / per chair" → "workplaces / per workplace"; "One stylist" → "One employee" |
| `vx/break-even-analyzer` | pro tip | kept | references/break-even.md | — |
| `pm/metrics-dashboard` | product metrics dashboard | partly kept, ~85% | references/metrics.md | cut: `$ARGUMENTS` → "the owner's business"; productcompass links and "For case studies" line (S-LINKS); Further Reading (S-LINKS); step 6 "Recommend tools" with vendor names (S-TOOLS); "Save ... as a markdown document" (S-TOOLS). Generalised: layout rows "HEALTH: [Latency] [Error Rate] [NPS]" → "[Complaints] [Returns] [Rating]"; "BUSINESS: [MRR] [CAC] [LTV] [Churn]" → "[Revenue] [Cost per request] [Earnings per sale] [Repeat rate]". Headings shifted one level down |
| `pm/pre-mortem` | pre-mortem: risk analysis for product launch | kept | references/stop-signals.md | — |
| `pm/pre-mortem` | purpose | kept | references/stop-signals.md | "on $ARGUMENTS" → "on the owner's plan" |
| `pm/pre-mortem` | context | kept | references/stop-signals.md | — |
| `pm/pre-mortem` | instructions | kept | references/stop-signals.md | "PRD" → "plan"; step 7 "Save the Output" dropped (S-TOOLS) |
| `pm/pre-mortem` | notes | kept | references/stop-signals.md | "(the live-qa skill)" dropped (S-LINKS); Further Reading dropped (S-LINKS) |
| `[NO DONOR]` | inputs, calculation, risk budget check | written | references/finmodel.md | from ZOSHYT.md tab 8, rozrakhunok.py, sprint component 11; 6 vs 12 months resolved by the operator: 12 months and 3 scenarios in chat, М1–М6 in the tab |

Added connective line at the top of stop-signals.md (how a risk becomes a stop signal): not in any donor; the only bridge between pre-mortem and the `stop_signals` field.

Order: break-even / metrics / stop-signals files follow MAP order; no block reordered. In SKILL.md the work order is inputs → earnings → break-even → 12 months and scenarios → risk budget → metrics → stop signals.
