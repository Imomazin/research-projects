# Key variable definitions

* `ai_broad`, `ai_core`: dictionary phrase matches per 10,000 words (broad: artificial intelligence, machine learning, generative AI, AI infrastructure, AI investment; core: first two).
* `capex_int`: capital expenditure / revenue, same period end. `capex_int_chg_next`: K(t+1) - K(t). `op_margin_next`: operating income / revenue at t+1. `rev_growth_next`: same-filing revenue growth at t+1.
* `xs`: broad disclosure standardised by its pooled standard deviation within each estimation sample.
* Fixed-effects outputs: `coef` per pooled SD; `se_cr1` CR1; `ci_lo`/`ci_hi` t(G-1); `p_wild`, `wild_lo`, `wild_hi` wild-cluster restricted bootstrap (Webb weights, 9,999 replications, seed 20261207); `n` firm-years; `firms` clusters.
* Scoreboard: `w_sd` within-firm SD of operating margin over the window; `w_any_loss` any loss year; `rel_margin` margin minus sector-year median; quintiles within sector and year.
