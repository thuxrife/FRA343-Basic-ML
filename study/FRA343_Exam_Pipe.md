# FRA343 Basic Machine Learning — Exact Exam Pipe & Study Sheet (Pages 1–113)

> **Scope:** [FRA343_BasicML -Student.pdf](file:///c:/Users/User/Documents/GitHub/FRA343-Basic-ML/class-slide/FRA343_BasicML%20-Student.pdf) **Pages 1–113** (ends at *Deceptive Statistics*; *Regression* on P114+ is excluded) fused with **Lecture 1** (`02:03:17`) & **Lecture 2** (`02:12:41`) by Asst. Prof. Paisit Khanarsa, PhD (FIBO, KMUTT).
>
> **Interactive Viewer:** Open [FRA343_Mindmap.html](file:///c:/Users/User/Documents/GitHub/FRA343-Basic-ML/study/FRA343_Mindmap.html) in any browser to pan/zoom and click every node in this pipe.

---

## 0. Exam Logistics & Cheat-Sheet Strategy (from Lecture 2 `02:09:25–02:11:40`)
- **Format:** 2-hour group exam (groups of **3**; exam pages can be unstapled and split across teammates).
- **Allowed:** Scientific calculator (**no phones**) + **1 A4 cheat sheet per person** (3 sheets per group — split Pillar 1, Pillar 2–3, and Formulas/Decision Router across the 3 sheets).
- **Expected Question Types Announced by Professor:**
  1. **Part 1 (Lecture 1):** Given an event $\to$ define a **Random Variable** (Domain, Range, mapping function), build its **Distribution Table** (and transform e.g. $Y = 2X - 1$), compute **$E[X]$, $\mathrm{Var}(X)$, SD, $\mathrm{Cov}(X,Y)$, $\mathrm{Corr}(X,Y)$**, and answer conceptual questions on **i.i.d. / Sample Mean / SE / CLT**. *(Binomial/Categorical/Uniform formulas are NOT heavily tested, but Area Under Curve for Uniform/Continuous IS fair game.)*
  2. **Part 2 (Lecture 2):** Given a **small unlabeled dataset** (types NOT told!) $\to$ identify **Data Types & Scales**, pick valid **Encoding / Scaling / Cleaning**, compute valid **Descriptive Stats**, choose the right **Bivariate Test (Corr / ANOVA / Chi-Square)** & **Visualization**, and interpret graphs / spot **Deceptive Statistics**.

---

## 1. Master Course Pipe — Exact Topic Dependency Flowchart

Every arrow `A --> B` shows **where topic B comes from** (its mathematical or workflow prerequisite) with **PDF pages** and **Video timestamps** (`L1` = Lecture 1, `L2` = Lecture 2).

```mermaid
flowchart TD
    %% PILLAR 1: BASIC PROBABILITIES & SAMPLING (Lecture 1, P003-P041)
    subgraph P1["PILLAR 1: Basic Probabilities & Sampling (L1 00:03–02:01 | P003–P041)"]
        N01["1. Population vs Sample\n(P004 | L1 00:03:49)\nFixed parameter μ vs Random sample x̄"]
        N02["2. Random Variable (RV)\n(P005–P008 | L1 00:14:52)\nFunction: Sample Space → Number"]
        N03["3. Distributions & Prob = Area\n(P009–P014 | L1 00:29:18)\nDiscrete PMF vs Continuous PDF"]
        N04["4. Common Distributions\n(P015–P018 | L1 00:46:04)\nBernoulli(p), Normal(μ,σ²), 68-95-99.7"]
        N05["5. Expectation & Variance\n(P019–P026 | L1 00:55:59)\nE[X], Var(X)=E[X²]-E[X]², SD"]
        N06["6. Functions of RVs & Linearity\n(P027–P032 | L1 01:15:12)\nE[aX+b], Var(aX+b)=a²Var(X), Var(X+Y)"]
        N07["7. Covariance & Correlation (RV)\n(P032–P033 | L1 01:22:53)\nLinear co-movement; Cov=0 ≠ indep"]
        N08["8. Equal vs Identical vs i.i.d.\n(P034 | L1 01:27:53)\nIndependent + Same Distribution"]
        N09["9. Sample Mean, SE & CLT\n(P035–P041 | L1 01:35:19)\nE[X̄]=μ, SE=σ/√n, X̄ → Normal"]

        N01 -->|"Sampling introduces randomness"| N02
        N02 -->|"Attach P(X=x) to every value"| N03
        N03 -->|"Named parametric families"| N04
        N03 -->|"Summarize RV into fixed numbers"| N05
        N04 -->|"μ & σ² parameterize Normal"| N05
        N05 -->|"Combine multiple sampled RVs"| N06
        N06 -->|"Cross-term in Var(X+Y)"| N07
        N07 -->|"When Cov=0 & same dist"| N08
        N06 -->|"Average of n RVs: X̄ = (1/n)ΣXi"| N09
        N08 -->|"i.i.d. makes Cov(Xi,Xj)=0"| N09
        N04 -->|"CLT converges to Normal"| N09
    end

    %% PILLAR 2: DATA REPRESENTATION & PREP (Lecture 2, P042-P064)
    subgraph P2["PILLAR 2: Data Representation & Prep (L2 00:05–00:57 | P042–P064)"]
        N10["10. Data Matrix (n × d)\n(P043–P044 | L2 00:06:06)\nRows = Samples xᵢ | Cols = Features Xⱼ"]
        N11["11. Data Types & 4 Scales\n(P045–P049 | L2 00:09:57)\nNominal, Ordinal | Interval, Ratio"]
        N12["12. Categorical Encoding\n(P050–P052 | L2 00:24:17)\nOne-Hot (Nominal) vs Ordinal (1..k)"]
        N13["13. Normalization & Standardization\n(P053–P054 | L2 00:31:52)\nMin-Max [0,1] vs Z-Score (μ=0, SD=1)"]
        N14["14. Data Quality & Cleaning\n(P055–P064 | L2 00:39:05)\nInconsistent Types, Missing, Duplicates"]

        N09 -->|"n i.i.d. samples stored as rows"| N10
        N10 -->|"Classify each feature column Xⱼ"| N11
        N11 -->|"Categorical cols → ML numbers"| N12
        N11 -->|"Numeric cols → common scale"| N13
        N05 -->|"Z-score uses x̄ and SD"| N13
        N10 -->|"Audit & clean raw matrix"| N14
        N11 -->|"Valid imputation depends on type"| N14
    end

    %% PILLAR 3: DESCRIPTIVE ANALYSIS & TESTS (Lecture 2, P065-P099)
    subgraph P3["PILLAR 3: Descriptive Analysis & Bivariate Tests (L2 00:57–01:58 | P065–P099)"]
        N15["15. Univariate Descriptive Stats\n(P065–P077 | L2 00:57:18)\nMean/Med/Mode, SD/Var, Skew, Kurtosis"]
        N16["16. Num–Num: Cov, Corr & Heatmap\n(P078–P086 | L2 01:10:32)\nPearson r ∈ [-1,1], Matrix diag = Var"]
        N17["17. Cat–Num: One-Way ANOVA\n(P087–P092 | L2 01:19:35)\nF = Var_between / Var_within, p < 0.05"]
        N18["18. Cat–Cat: Crosstab & Chi-Square\n(P093–P099 | L2 01:40:41)\nχ² = Σ(fo-fe)²/fe, p < 0.05"]

        N14 -->|"Clean data before analysis"| N15
        N11 -->|"Scale restricts Mode/Med/Mean"| N15
        N05 -->|"Sample counterparts of E[X], Var(X)"| N15
        N07 -->|"Sample Cov/Corr on 2 Numeric cols"| N16
        N15 -->|"Uses x̄, ȳ, sX, sY"| N16
        N15 -->|"Compares group means & variances"| N17
        N11 -->|"Routes pair by (Type1, Type2)"| N16
        N11 -->|"Cat + Num pair"| N17
        N11 -->|"Cat + Cat pair"| N18
    end

    %% PILLAR 4: VISUALIZATION & DECEPTIVE STATS (Lecture 2, P100-P113)
    subgraph P4["PILLAR 4: Visualization & Deceptive Stats (L2 01:58–02:09 | P100–P113)"]
        N19["19. Data Visualization Suite\n(P100–P111 | L2 01:58:50)\nHist/Density/Box/Ridgeline/Scatter/Bar"]
        N20["20. Deceptive Statistics\n(P112–P113 | L2 02:06:43)\nAnscombe's Quartet: Stats alone LIE!"]

        N15 -->|"1 Numeric: Hist, Density, Boxplot"| N19
        N16 -->|"2 Numeric: Scatterplot, Heatmap"| N19
        N17 -->|"Cat+Num: Boxplot, Ridgeline"| N19
        N18 -->|"Cat+Cat: Clustered / 100% Stack Bar"| N19
        N19 -->|"Always pair stats + visual check"| N20
        N16 -->|"Same r, x̄, SD can hide curves/outliers"| N20
    end
```

---

## 2. Exam Decision Router (Unlabeled Data $\to$ Exact Tool)

Use this lookup table immediately on **Part 2** of the exam when given raw columns without labels:

### A. Single Column (Univariate)
| Scale | Order? | Equal Diff? | True Zero? | Valid Stats | ML Encoding / Scaling | Best Visual |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **Nominal** (Gender, Hair) | No | No | No | Count, **Mode** | **One-Hot Encoding** | Bar Plot |
| **Ordinal** (Cold/Warm/Hot) | Yes | No | No | Count, Mode, **Median** | **Ordinal Encoding** (`1..k`) | Bar Plot (ordered) |
| **Interval** (°C, °F) | Yes | Yes (`+,-`) | No | Count, Mode, Median, **Mean**, SD | Min-Max or Z-Score | Histogram / Density / Boxplot |
| **Ratio** (Age, Price, Kelvin) | Yes | Yes (`+,-`) | **Yes** (`×,÷`) | All above + Ratios | Min-Max or Z-Score | Histogram / Density / Boxplot |

### B. Pair of Columns (Bivariate Relationship)
| Feature Pair | Statistical Test | Decision Rule | Best Visualization | Key Limitation / Exam Trap |
| :--- | :--- | :--- | :--- | :--- |
| **Num + Num** | Sample **Covariance** & **Pearson Correlation** ($r$) | $\|r\| \to 1$ strong linear; $r \approx 0$ no *linear* relation | **Scatterplot** (add color = 3rd Cat dim) & **Correlation Heatmap** | **Linear only!** $r = 0$ does NOT rule out U-shape/curve. |
| **Cat + Num** | **One-Way ANOVA** (`f_oneway`) | High $F = \frac{\text{Var}_{\text{between}}}{\text{Var}_{\text{within}}}$, **$p < 0.05$** $\to$ reject $H_0$ (at least 1 group mean differs) | **Boxplot** (robust to skew) or **Ridgeline Plot** | Assumes normality + equal variance; **linear separation of means only** (fails on concentric "donut" data!). |
| **Cat + Cat** | **Chi-Square Test** (`chi2_contingency`) | High $\chi^2 = \sum \frac{(f_o - f_e)^2}{f_e}$, **$p < 0.05$** $\to$ reject $H_0$ (variables are related) | **Clustered Bar** or **100% Stacked Bar** | Compare **proportions**, NOT raw bar heights! Choose X-axis as the cause/condition (e.g., Gender $\to$ Loan Approval). |

---

## 3. Node-by-Node Exam Study Sheet (PDF Skeleton + Video Insights)

### PILLAR 1 — Basic Probabilities & Sampling (Lecture 1 | Pages 3–41)

#### Node 1: Population vs. Sample (`P004` | `L1 00:03:49–00:13:17`)
- **PDF Skeleton:** **Population parameter** ($\mu, \sigma^2$) = fixed number describing the whole population. **Sample statistic** ($\bar{x}, s^2$) = estimate computed from a sample.
- **Professor's Video Insight:**
  - $\mu$ is *"God's secret"* (`L1 00:09:56`) — fixed and deterministic, never random, but impossible to collect in full (e.g., all KMUTT salaries).
  - $\bar{x}$ IS **random** because every person sampling gets a different subset (`L1 00:08:25`). Every ML model trained on sampled data inherits this randomness — hence ML deployment is called **Inference** (`L1 01:36:32`).
- **Feeds into:** Random Variable (since sampling produces random outcomes).

#### Node 2: Random Variable (`P005–P008` | `L1 00:14:52–00:28:56`)
- **PDF Skeleton:** A **function** mapping outcomes from the **Sample Space** (Domain) to **Numbers** (Range). Notation: **UPPERCASE** ($X, Y, Z$) = Random Variable; **lowercase** ($x, y, z$) = fixed/regular value.
- **Professor's Video Insight:**
  - **EXAM ALERT (`L1 00:19:34, 00:22:35`):** Professor explicitly stated the exam will give an Event and ask you to define the RV: write **Domain**, **Range**, and the **mapping function** cleanly (assign sensible integers like `0, 1, 2, 3`, not weird decimals).
  - Example (`P007`): Draw 3 students from 100 $\to$ Domain = all samples of size 3; Range = `{0, 1, 2, 3}` DS students.
  - Math with RVs (`P008`): $Y = (X_1 + X_2 + X_3)/3$ is itself a **Random Variable** ("multiverse" of possible student grades, `L1 00:27:22`).
- **Feeds into:** Distributions (we need probabilities for each possible value).

#### Node 3: Distributions & Probability = Area (`P009–P014` | `L1 00:29:18–00:45:42`)
- **PDF Skeleton:** A distribution needs **two things**: (1) all possible values, (2) probabilities in $[0,1]$ summing to $1$.
  - **Discrete:** Probability table $P(X=x)$, $\sum_x P(X=x)=1$.
  - **Continuous:** Density curve (PDF); **Probability = Area under the curve**, total area = $1$.
  - **Empirical vs. True Distribution (`P011`):** Flipping `{H, H, T}` gives empirical $2/3 \neq 0.5$.
- **Professor's Video Insight:**
  - **EXAM ALERT (`L1 00:31:49`):** Expect a question asking you to construct a distribution table!
  - Why Continuous uses **Density** instead of $P(X=x)$ (`L1 00:43:58`): A single point has width $0$, so area $= 0$ ($P(X=7)=0$ for continuous); you must integrate over an interval.
  - Small sample bias (`L1 00:38:26`): Training ML on tiny/biased empirical samples ruins **Generalization**.
- **Feeds into:** Common Distributions & Expectation/Variance.

#### Node 4: Common Distributions (`P015–P018` | `L1 00:46:04–00:55:29`)
- **PDF Skeleton:**
  - **Bernoulli($p$):** $X \in \{0, 1\}$, $P(X=1)=p, P(X=0)=1-p$ ("indicator RV"). Notation: $X \sim \mathrm{Bernoulli}(p)$.
  - **Binomial($n,p$):** # of 1s in $n$ independent Bernoulli trials. **Categorical($p_1,\dots,p_k$)**. **Uniform$[a,b]$:** flat density $1/(b-a)$.
  - **Normal($\mu, \sigma^2$):** Center $\mu$, spread $\sigma$. **68–95–99.7 Rule:** $\pm 1\sigma \approx 68.3\%$, $\pm 2\sigma \approx 95.5\%$, $\pm 3\sigma \approx 99.7\%$.
- **Professor's Video Insight:**
  - **EXAM ALERT (`L1 00:47:11, 00:49:57`):** Transform exercise like $Y = 2X - 1$ for $X \sim \mathrm{Bernoulli}(p)$ $\to$ values become $\{1, -1\}$ while **probabilities stay the same** ($p, 1-p$). Binomial/Categorical won't be heavily tested, but **Uniform area-under-curve** and **Normal parameter notation** WILL.
  - **EXAM TRAP (`L1 00:52:28`):** In $\mathcal{N}(\mu, \sigma^2)$, the second parameter is **Variance ($\sigma^2$)**, NOT Standard Deviation ($\sigma$)! Also $\pm 3\sigma$ is used to filter outliers (`L1 00:54:22`).
- **Feeds into:** Expectation/Variance & CLT.

#### Node 5: Expectation & Variance of an RV (`P019–P026` | `L1 00:55:59–01:15:05`)
- **PDF Skeleton:**
  - **Expectation:** $E[X] = \sum_x x \cdot P(X=x)$ (weighted average; same units as $X$).
  - **Variance:** $\mathrm{Var}(X) = E[(X - E[X])^2] = E[X^2] - (E[X])^2$ (computational formula; squared units).
  - **Standard Deviation:** $\mathrm{SD}(X) = \sqrt{\mathrm{Var}(X)}$ (original units).
  - If $X$ is centered ($E[X]=0$), then $\mathrm{Var}(X) = E[X^2]$.
- **Professor's Video Insight:**
  - **EXAM TRAP (`L1 00:58:59`):** $E[X]$ and $\mathrm{Var}(X)$ are **FIXED NUMBERS (constants)**, NOT Random Variables! They are operators that collapse an RV into a number.
  - $E[X]$ does **not** have to be a possible value of $X$ (e.g., fair coin $E[X]=0.5$, die roll $E[X]=3.5$, $\mathrm{Var}(X) = 91/6 - 3.5^2 = 35/12 \approx 2.92$).
  - Why learn this for ML (`L1 01:12:38`): Advanced ML/RL loss functions (like MSE) are written in terms of $E[\cdot]$.
- **Feeds into:** Functions of Multiple RVs & Univariate Sample Stats.

#### Node 6: Functions of Multiple RVs & Linearity (`P027–P032` | `L1 01:15:12–01:22:53`)
- **PDF Skeleton:**
  - A function of RVs (like $\max(X_1,\dots,X_n)$ or $\frac{1}{n}\sum X_i$) is **still an RV**!
  - **Expectation is linear:** $E[aX + b] = aE[X] + b$; $E[X + Y] = E[X] + E[Y]$ (**always**, even if dependent!). For non-linear $g$, $E[g(X)] \neq g(E[X])$ in general.
  - **Variance is NOT linear:** $\mathrm{Var}(aX + b) = a^2\mathrm{Var}(X)$ (shifting by $+b$ doesn't change spread; scaling by $a$ scales variance by $a^2$ and SD by $|a|$).
  - **Sum of RVs:** $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X, Y)$.
- **Professor's Video Insight:**
  - **Crucial Mental Model (`L1 01:16:37`):** If your dataset has $1{,}000$ samples of Age, in theory you have **$1{,}000$ separate Random Variables** $X_1, \dots, X_{1000}$, NOT 1 RV!
- **Feeds into:** Covariance & Sample Mean derivation.

#### Node 7: Covariance & Correlation of RVs (`P032–P033` | `L1 01:22:53–01:27:42`)
- **PDF Skeleton:**
  - $\mathrm{Cov}(X, Y) = E[(X - E[X])(Y - E[Y])] = E[XY] - E[X]E[Y] \in (-\infty, +\infty)$. Note $\mathrm{Cov}(X, X) = \mathrm{Var}(X)$.
  - $\mathrm{Corr}(X, Y) = \frac{\mathrm{Cov}(X, Y)}{\mathrm{SD}(X)\,\mathrm{SD}(Y)} \in [-1, +1]$.
- **Professor's Video Insight:**
  - **EXAM ALERT (`L1 01:27:02`):** Definitely on the exam — **never mix up Covariance vs. Correlation**! Covariance is unbounded so you can't tell "how strong"; Correlation normalizes it to $[-1, +1]$.
  - **EXAM TRAP (`L1 01:24:20`):** Independent $\implies \mathrm{Cov}(X,Y)=0$, **but the converse is FALSE!** $\mathrm{Cov}(X,Y)=0$ only means **no linear relationship** — $X$ and $Y$ can still have a strong non-linear relationship.
- **Feeds into:** i.i.d. & Sample Covariance/Correlation Matrix (P078–P086).

#### Node 8: Equal vs. Identically Distributed vs. i.i.d. (`P034` | `L1 01:27:53–01:35:19`)
- **PDF Skeleton:**
  - **Equal ($X = Y$):** $X(s) = Y(s)$ for every sample $s$.
  - **Identically Distributed:** Same distribution, not necessarily equal values (e.g., die roll $X$ vs. $Y = 7 - X$ have identical distributions but $X \neq Y$).
  - **i.i.d. (Independent & Identically Distributed):** Same distribution **AND** knowing $X$ gives zero information about $Y$.
- **Professor's Video Insight:**
  - In ML (`L1 01:32:46`), ideal training samples must be **i.i.d.** so samples don't contaminate/depend on each other.
- **Feeds into:** Sample Mean & CLT (i.i.d. kills all $\mathrm{Cov}(X_i, X_j) = 0$ terms!).

#### Node 9: Sample Mean, Standard Error & CLT (`P035–P041` | `L1 01:35:19–02:01:05`)
- **PDF Skeleton:**
  - Sample $X_1, \dots, X_n$ drawn i.i.d. (uniformly at random with replacement) from population $(\mu, \sigma)$.
  - **Sample Mean:** $\bar{X} = \frac{1}{n}\sum_{i=1}^n X_i$ (**an RV!**).
  - $E[\bar{X}] = \mu$, $\mathrm{Var}(\bar{X}) = \frac{\sigma^2}{n}$, **Standard Error** $\mathrm{SE} = \mathrm{SD}(\bar{X}) = \frac{\sigma}{\sqrt{n}}$.
  - **SD vs. SE (`P039`):** SD = variability within a single sample/population; SE = precision/uncertainty of the *estimated mean* (quadruple $n \implies$ SE halves).
  - **Central Limit Theorem (`P040–P041`):** For any population distribution, when $n$ is large (often $n \ge 30$ if symmetric, larger if skewed), $\bar{X} \approx \mathcal{N}(\mu, \sigma^2/n)$.
- **Professor's Video Insight:**
  - **HUGE EXAM TRAP (`L1 01:59:49`):** CLT does **NOT** mean the raw data becomes Normal when you collect more samples! It means the distribution of the **sample mean $\bar{X}$** becomes Normal.
  - Also (`L1 02:00:42`): $n \ge 30$ is a *statistics* rule of thumb, NOT enough for deep learning/ML.
- **Feeds into:** Data Matrix (storing those $n$ sampled observations in ML).

---

### PILLAR 2 — Data Representation & Preparation (Lecture 2 | Pages 42–64)

#### Node 10: Data Matrix (`P043–P044` | `L2 00:06:06–00:09:49`)
- **PDF Skeleton:** Dataset $D \in \mathbb{R}^{n \times d}$: **Rows** $\mathbf{x}_i = (x_{i1}, \dots, x_{id})$ = $i$-th sample/instance; **Columns** $X_j = (x_{1j}, \dots, x_{nj})$ = $j$-th feature/attribute.
- **Professor's Video Insight:** Slice **by row** when feeding samples into a model; slice **by column** when inspecting feature distributions (`L2 00:09:08`). *(Slide P044 has a small typo $x_{1jj}$ — ignore the extra $j$, `L2 00:09:27`.)*
- **Feeds into:** Data Types & Data Cleaning.

#### Node 11: Data Types & 4 Measurement Scales (`P045–P049` | `L2 00:09:57–00:24:17`)
- **PDF Skeleton:**
  - **Quantitative (Numeric):** **Discrete** (countable integers) vs. **Continuous** (real-valued); also **Interval** (differences only, no true zero — e.g., °C/°F) vs. **Ratio** (true zero, ratios valid — e.g., Age, Kelvin).
  - **Qualitative (Categorical):** **Nominal** (unordered, `=` only — e.g., Gender, Hair) vs. **Ordinal** (ordered, `=, <, >` — e.g., Education, Cold/Warm/Hot).
- **Professor's Video Insight:**
  - **EXAM ALERT (`L2 00:16:12, 00:23:35`):** How to tell **Ordinal vs. Discrete Numeric** on the exam? Ask: *Does `4 + 3 = 7` make mathematical sense?* If NO (e.g., Happy + Unhappy), it is **Ordinal**, NOT Discrete Numeric!
  - Nominal cannot use Median (can't sort) or Mean (`0.8` gender makes no sense, `L2 00:21:20`).
- **Feeds into:** Categorical Encoding, Scaling, Univariate Stats, and Bivariate Test Routing.

#### Node 12: Categorical Encoding (`P050–P052` | `L2 00:24:17–00:31:35`)
- **PDF Skeleton:** ML models need numbers:
  - **Nominal $\to$ One-Hot Encoding:** 1 column with $k$ categories $\to$ $k$ binary (`0/1`) columns.
  - **Ordinal $\to$ Ordinal Encoding:** Assign ordered integers `1, 2, ..., k`.
- **Professor's Video Insight:**
  - **Why One-Hot for Nominal (`L2 00:27:18–00:29:32`)?** If you assign `Male=0, Female=1, Other=2`, distance $|0-2|=2$ vs. $|0-1|=1$ injects a **fake ordering**. One-Hot turns categories into **equidistant unit vectors** so every pair has identical distance!
  - Note (`L2 00:26:41`): You do **NOT** need One-Hot just to do descriptive stats (Mode / Bar Plot) — only when feeding into ML models.
- **Feeds into:** ML-ready feature matrix.

#### Node 13: Normalization & Standardization (`P053–P054` | `L2 00:31:52–00:39:05`)
- **PDF Skeleton:**
  - **Min-Max Normalization:** $x_{\text{norm}} = \frac{x - x_{\min}}{x_{\max} - x_{\min}} \in [0, 1]$ (preserves exact shape, rescales range).
  - **Z-Score Standardization:** $x_{\text{std}} = \frac{x - \bar{x}}{\mathrm{SD}}$ (shifts mean to $0$, rescales SD to $1$; values are NOT bounded to $[0,1]$).
- **Professor's Video Insight (`L2 00:37:46`):**
  - Classical ML often defaults to **Min-Max**; **Deep Learning / CNNs** prefer **Standardization** (keeps activations centered around 0 across layers). Skip scaling when doing simple single-feature EDA (`L2 00:34:38`).
- **Feeds into:** Fair multi-feature comparison & ML inputs.

#### Node 14: Data Quality & Data Cleaning (`P055–P064` | `L2 00:39:05–00:57:09`)
- **PDF Skeleton:** 6 quality criteria: **Accurate/Precise, Complete, Consistent, Valid, Uniform, Unique**. Cleaning = **Detect $\to$ Correct**:
  1. **Inconsistent Datatypes (`P057–P058`):** e.g., `Good` mixed with `1` $\to$ standardize to one type.
  2. **Missing Values (`P059–P062`):** Drop rows (if huge dataset & small random %) OR Single Imputation: **Arithmetic Mean/Median**, **Regression Imputation** ($\hat{y} = \beta_1 x + \beta_0$), or **Hot-Deck** (nearest neighbor / LOCF).
  3. **Duplicate Data (`P063–P064`):** Keep the most accurate/up-to-date record, drop duplicates.
- **Professor's Video Insight:**
  - **Missing Value Exam Trap (`L2 00:45:09–00:49:17`):** Don't blindly plug in Mean! First check (1) **Distribution skew** (if skewed, use **Median**, not Mean) and (2) **Correlation with another feature** (e.g., low IQ rows missing Job Performance: plugging overall Mean `11.7` is wrong; use **Regression Imputation** if scatterplot shows a clear trend!).
  - **Hot-Deck (`L2 00:55:36`):** Computes distance to find nearest neighbor (KNN idea); watch out not to accidentally create an exact duplicate!
- **Feeds into:** Descriptive Analysis (garbage in = garbage out).

---

### PILLAR 3 — Descriptive Analysis & Bivariate Tests (Lecture 2 | Pages 65–99)

#### Node 15: Univariate Descriptive Statistics (`P065–P077` | `L2 00:57:18–01:10:32`)
- **PDF Skeleton:**
  - **Central Tendency:** Mean $\bar{x} = \frac{1}{n}\sum x_i$, Median (middle value after sorting; **robust to outliers**), Mode (most frequent).
  - **Spread:** Sample SD $s = \sqrt{\frac{1}{n-1}\sum_{i=1}^n (x_i - \bar{x})^2}$, Sample Variance $s^2$.
  - **Shape:** **Skewness** (symmetry; Normal $= 0$; Positive/Right-skewed $\implies \text{Mode} < \text{Median} < \text{Mean}$; Negative/Left-skewed $\implies \text{Mean} < \text{Median} < \text{Mode}$) & **Kurtosis** (tail-heaviness / peakedness; Normal excess kurtosis $= 0$).
- **Professor's Video Insight (`L2 01:03:43–01:07:22`):**
  - **Goldilocks SD for ML:** Too low SD $\approx 0$ = almost constant feature (useless for prediction); too high/flat SD = no clear pattern.
  - **Skewness check (`L2 01:02:09`):** If Mean and Median are far apart, the data is skewed $\to$ **don't trust Mean**; use Median.
- **Feeds into:** Covariance/Correlation, ANOVA, and Univariate Visualizations.

#### Node 16: Num–Num — Covariance, Correlation & Heatmap (`P078–P086` | `L2 01:10:32–01:18:27`)
- **PDF Skeleton:**
  - Sample Covariance: $\mathrm{cov}(X,Y) = \frac{1}{n-1}\sum_{i=1}^n (x_i - \bar{x})(y_i - \bar{y}) \in (-\infty, +\infty)$.
  - Pearson Correlation: $\mathrm{corr}(X,Y) = \frac{\mathrm{cov}(X,Y)}{s_X s_Y} \in [-1, +1]$.
  - **Covariance Matrix $C$:** $C_{ij} = \mathrm{cov}(X_i, X_j)$; **diagonal $C_{ii} = \mathrm{Var}(X_i)$**! Visualized as a **Correlation Heatmap**.
- **Professor's Video Insight & Slide Typo:**
  - **SLIDE TYPO ALERT (`P083`):** Slide P083 says *"The value of covariance lies between -1 and +1"* — **WRONG!** That is **Correlation**; Covariance is $(-\infty, +\infty)$ (`P079`).
  - **Numeric ONLY (`L2 01:17:45`):** Putting Nominal data into a correlation heatmap is invalid!
  - **Linear ONLY (`L2 01:13:25`):** Pearson $r$ misses non-linear trends.
- **Feeds into:** Scatterplot, Heatmap, and Anscombe's Quartet.

#### Node 17: Cat–Num — One-Way ANOVA (`P087–P092` | `L2 01:19:35–01:40:41`)
- **PDF Skeleton:** Tests whether group means of a Numeric variable differ across a Categorical variable ($k \ge 2$ groups):
  - $H_0$: All group means are equal ($\mu_1 = \mu_2 = \dots = \mu_k$).
  - $H_1$: At least one group mean differs.
  - $F = \frac{\text{Variance Between Groups}}{\text{Variance Within Groups}}$. High $F$ + **$p < 0.05$** $\to$ statistically significant relationship (`scipy.stats.f_oneway`).
- **Professor's Video Insight:**
  - **Visual Intuition (`L2 01:32:56`):** High $F$ = group clusters are far apart (*Between* high) and tightly packed (*Within* low).
  - **EXAM TRAP — Assumptions & Donut Counterexample (`L2 01:29:31, 01:38:20`):** ANOVA assumes **Normality** and **equal group variances**, and only detects **linear separation of means**. If two classes form concentric rings ("donut"), their means overlap identically so ANOVA gives $p > 0.05$ even though they are strongly related non-linearly! Always pair ANOVA with a **Boxplot**.
- **Feeds into:** Boxplot / Ridgeline visualization.

#### Node 18: Cat–Cat — Crosstab & Chi-Square Test (`P093–P099` | `L2 01:40:41–01:58:46`)
- **PDF Skeleton:** Tests association between **two Categorical** variables (`pd.crosstab` + `scipy.stats.chi2_contingency`):
  - $H_0$: No relationship (independent). $H_1$: Relationship exists.
  - $\chi^2 = \sum \frac{(f_o - f_e)^2}{f_e}$, where expected count $f_e = \frac{\text{Row Total} \times \text{Col Total}}{N}$.
  - High $\chi^2$ + **$p < 0.05$** $\to$ statistically significant relationship.
- **Professor's Video Insight:**
  - **Step-by-step hand calculation (`L2 01:54:50–01:57:35`):** Build contingency table $\to$ compute $f_e = N \cdot \frac{\text{Row}}{N} \cdot \frac{\text{Col}}{N} = \frac{\text{Row} \times \text{Col}}{N}$ for every cell $\to$ sum $(f_o - f_e)^2 / f_e$.
  - **EXAM TRAP (`L2 01:48:42–01:50:49`):** Never judge Cat–Cat association by **raw bar heights**! Always compare **proportions** (e.g., `2:5` vs. `4:10` are the exact same ratio $\to$ independent!). Put the condition/input on the X-axis (Gender $\to$ Loan Approval, not vice versa).
  - Note (`L2 01:51:38`): Raw $\chi^2$ (or $F$) alone doesn't prove significance without its $p$-value (unlike $r \in [-1,1]$, $\chi^2$ and $F$ are unbounded).
- **Feeds into:** Bar Plot / Clustered Bar / 100% Stacked Bar.

---

### PILLAR 4 — Data Visualization & Deceptive Statistics (Lecture 2 | Pages 100–113)

#### Node 19: Basic Data Visualization (`P100–P111` | `L2 01:58:50–02:06:42`)
- **PDF Skeleton:**
  - **1 Numeric:** **Histogram** (binned counts), **Density Plot** (smooth KDE curve), **Boxplot** ($Q_1$, Median $Q_2$, $Q_3$, $\mathrm{IQR} = Q_3 - Q_1$, whiskers at $Q_1 - 1.5\,\mathrm{IQR}$ & $Q_3 + 1.5\,\mathrm{IQR}$, dots beyond = outliers).
  - **Cat + Num:** **Grouped Boxplot** (professor's favorite — robust!) or **Ridgeline Plot** (stacked densities per group).
  - **2 Numeric (+ optional Cat):** **Scatterplot** (color-code a 3rd Categorical variable to reveal 3D / non-linear patterns!), **Heatmap** (matrix values as colors — professor recommends sticking to Correlation/Covariance heatmaps for this class, `L2 02:04:42`).
  - **Cat / Cat+Cat:** **Bar Plot**, **Clustered Bar Plot**, **Stacked Bar Plot**, **100% Stacked Bar Plot** (makes proportion comparison effortless!).
- **Professor's Video Insight (`L2 01:59:43, 02:01:51`):** Expect exam questions asking you to **sketch/interpret a Histogram** or pick the right plot for a given data-type pair.
- **Feeds into:** Deceptive Statistics (the climax of the exam scope!).

#### Node 20: Deceptive Statistics — Anscombe's Quartet (`P112–P113` | `L2 02:06:43–02:09:25`)
- **PDF Skeleton:** 4 datasets (`i, ii, iii, iv`) with **identical** Mean($x$), Mean($y$), SD($x$), SD($y$), Pearson Correlation ($r \approx 0.82$), and Linear Regression line — yet plotting them reveals:
  - **(i)** Clean linear trend
  - **(ii)** Smooth **non-linear curve** (parabola)
  - **(iii)** Perfect line + **1 extreme outlier** pulling the slope/mean
  - **(iv)** Vertical line (constant $x$, near-zero variance!) + **1 leverage outlier** creating a fake correlation
- **Professor's Final Takeaway (`L2 02:08:48`):**
  > *"Statistics alone cannot tell the full story — Descriptive Statistics can become **Deceptive Statistics**. You MUST always inspect BOTH statistics AND visualization together!"*
