# Subject profiles

Choose the profile that matches the subject. Each profile sets the emphasis; the fixed rules in SKILL.md always apply.

Contents: Humanities and history · Natural sciences and engineering · Mathematics and statistics · Social sciences and policy · Business and entrepreneurship · Microeconomics · Accounting and the general ledger · Finance · Law

---

## Humanities and history

- **Emphasis:** the argument, the context and the sources. Interpretation must be labelled as interpretation.
- **Content pattern:** situation before → the event or idea → contemporary reception → later assessment.
- **Visuals:** timelines, annotated source extracts (short, attributed), maps where geography matters, comparison tables of positions.
- **Sources:** primary texts and archives first; then peer-reviewed historiography. Show dates with the event they belong to.
- **Pitfalls:** presenting one historian's view as settled fact; quoting at length; a timeline without sources.

## Natural sciences and engineering

- **Emphasis:** mechanism, evidence and quantities with units.
- **Content pattern:** question → model or mechanism → experiment or data → result → limits.
- **Visuals:** diagrams of systems or processes, native charts of data, schematic flow diagrams (use `process_flow`).
- **Sources:** original studies, standards bodies, peer-reviewed reviews. Report uncertainty and sample sizes where known.
- **Pitfalls:** unlabelled axes; mixing units; claiming causation from correlation.

## Mathematics and statistics

- **Emphasis:** definitions, notation and worked calculations.
- **Content pattern:** definition → intuition → formula → worked example → what the result means.
- **Visuals:** `formula_block` for each key result; function graphs with `xy_chart`; step-by-step calculation tables.
- **Sources:** textbooks and original papers for theorems and named results.
- **Pitfalls:** formulas without an explanation of each symbol; a worked example whose numbers do not match the stated formula.

## Social sciences and policy

- **Emphasis:** evidence, measurement and the trade-offs between positions.
- **Content pattern:** problem and its measurement → evidence for each position → policy options and their costs → limits of the evidence.
- **Visuals:** comparison tables, bar charts of official statistics, timelines of policy changes.
- **Sources:** official statistics offices, international organisations, peer-reviewed studies. Name the date of each dataset.
- **Pitfalls:** presenting a policy preference as a finding; using outdated statistics without the date.

---

## Business and entrepreneurship fundamentals

- **Emphasis:** the decision the concept supports. Each concept should answer "what would a manager do differently because of this?"
- **Content pattern:** the business problem → the concept (definition) → a worked example with a realistic company → the decision it informs → common mistakes.
- **Visuals:** `kpi_row` for headline figures (margin, growth, customers); `bar_chart` for comparisons; `process_flow` for business processes (order to cash, funding stages); `table` for option comparisons (e.g. business forms: sole trader, partnership, company).
- **Examples:** use a small invented but plausible business with explicit numbers, and label it as illustrative.
- **Sources:** textbooks on entrepreneurship and management; official business registration or statistics offices for facts about business forms and rules in a given country; data from named studies for survey statistics.
- **Pitfalls:** generic advice without numbers; success stories without evidence of how common they are.

## Microeconomics

- **Emphasis:** models, their assumptions, and the direction and size of effects.
- **Content pattern:** the question → the model and its assumptions → the graph or equation → the worked numerical example → where the model fails.
- **Visuals:** supply and demand graphs with `xy_chart` (label curves, equilibrium point, and the price and quantity values); `formula_block` for elasticity and similar measures; `table` for market-structure comparisons (perfect competition, monopoly, oligopoly, monopolistic competition).
- **Worked example:** demand Qd = 100 − 2P. At P = 20, Qd = 60. Price elasticity of demand = (dQ/dP) × (P/Q) = −2 × (20/60) ≈ −0.67, so demand is inelastic at that point. Always recompute such figures before putting them on a slide.
- **Sources:** standard textbooks for models; statistics offices or central banks for real prices, quantities and rates, with dates.
- **Pitfalls:** plotting curves with unlabelled axes or no equilibrium marked; confusing a movement along a curve with a shift of the curve; stating model results as empirical facts.

## Accounting and the general ledger

- **Emphasis:** the logic of double-entry and the step-by-step flow from transaction to financial statement. Accuracy is everything: every journal entry must balance.
- **Content pattern:** the question (what the ledger records) → the double-entry rule → one transaction walked through → T-accounts → trial balance → statements.
- **Visuals:**
  - `t_account` pairs to show each transaction's debit and credit sides.
  - `table` for journal entries (date, account, debit, credit) and the trial balance.
  - `process_flow` for the cycle: transaction → journal → ledger → trial balance → financial statements.
  - `formula_block` for the accounting equation: Assets = Liabilities + Equity.
- **Worked example (verified arithmetic):** a company sells goods on credit for 1,000.
  - Journal entry: Debit Accounts Receivable 1,000; Credit Sales Revenue 1,000. Total debits = total credits = 1,000.
  - When the customer pays: Debit Cash 1,000; Credit Accounts Receivable 1,000.
  - After both entries, Accounts Receivable is 0 and Cash has increased by 1,000.
- **Rules to state correctly:** debits increase assets and expenses; credits increase liabilities, equity and revenue. Attribute the conventions to the textbook or to the accounting standard in use, and name the standard where it applies (e.g. IFRS or a national GAAP) without inventing paragraph numbers.
- **Sources:** accounting textbooks; the chart of accounts conventions; the standard-setter's published framework or standards (IFRS Foundation, FASB, or the national standard body).
- **Pitfalls:** unbalanced entries; mixing up debit and credit for revenue; presenting one jurisdiction's rules as universal.

## Finance

- **Emphasis:** valuation and risk, with the assumptions made explicit.
- **Content pattern:** the cash flows → the discount rate or risk measure → the calculation → sensitivity to the assumptions.
- **Visuals:** `table` of cash flows with discount factors; `xy_chart` for sensitivity curves; `kpi_row` for key outputs.
- **Worked example:** present value of 1,100 received in one year at a 10% rate = 1,100 / 1.10 = 1,000. Recompute every figure.
- **Sources:** finance textbooks; market data from named exchanges or central banks, with dates. State that it is not investment advice when the deck discusses real assets.
- **Pitfalls:** unstated assumptions; presenting one scenario as the forecast.

## Law

- **Emphasis:** the rule, its source and how it applies.
- **Content pattern:** the question → the legal rule with its source → the case or application → the exceptions.
- **Visuals:** comparison tables of rules across jurisdictions; process flows for procedures; timelines of legal developments.
- **Sources:** primary legislation and official case reports; cite the jurisdiction and date.
- **Pitfalls:** stating a rule without its source; presenting a legal opinion as settled law. The deck should say it is general information, not legal advice.

---

## Blending profiles

When a deck crosses fields (for example, a business case with an economics model and a historical section), use the profile for each section and keep one consistent visual identity across the deck. State the blend in the plan.
