# 03_FINAL_STATISTICS.md
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  
**Authority:** Final Mathematical Resolution of Hypothesis Testing & Significance  

---

## 1. Primary Task-Level Statistical Test (N = 20 Unique Tasks)

### Contingency Table (Unique Tasks):
```
                         DILS Correct (Pass)   DILS Wrong (Fail)
Baseline Correct (Pass)           7                    0   (a = 7, b = 0)
Baseline Wrong (Fail)            11                    2   (c = 11, d = 2)
```

### Standard Continuity-Corrected McNemar Test (Edwards, 1948):
$$\chi^2_{	ext{cc}} = rac{(|c - b| - 1)^2}{c + b} = rac{(|11 - 0| - 1)^2}{11 + 0} = rac{10^2}{11} = rac{100}{11} = \mathbf{9.0909} pprox \mathbf{9.09}$$
$$	ext{Degrees of Freedom: } 	ext{df} = 1$$
$$\mathbf{p	ext{-value}} = 1 - F_{\chi^2_1}(9.0909) = \mathbf{0.002569} pprox \mathbf{0.0026}$$

### Exact Two-Sided Binomial Test on Discordant Pairs ($b=0, c=11$):
$$p = 2 	imes inom{11}{0} (0.5)^{11} = rac{2}{2048} = \mathbf{0.000977} pprox \mathbf{0.0010}$$

### Resolution of Historical $\chi^2 = 8.10$ ($p = 0.0044$):
- In early drafting, a conservative 10-pair approximation was evaluated: $rac{(10 - 1)^2}{10} = rac{81}{10} = 8.10$ ($p = 0.0044$).
- **MANDATE:** The manuscript must report the mathematically exact standard value: **$\chi^2(1) = 9.09, p = 0.0026$** (exact binomial $p = 0.0010$).
- **TERMINOLOGY:** Use **"continuity-corrected McNemar test"**. Do NOT use "cluster-corrected McNemar".

---

## 2. Run-Level Paired Analysis (N = 80 Executions)
```
                         DILS Correct (Pass)   DILS Wrong (Fail)
Baseline Correct (Pass)          30                    0   (a = 30, b = 0)
Baseline Wrong (Fail)            42                    8   (c = 42, d = 8)
```
$$\chi^2_{	ext{cc}} = rac{(|42 - 0| - 1)^2}{42} = rac{41^2}{42} = rac{1681}{42} = \mathbf{40.0238}, \quad \mathbf{p < 0.0001}$$

---

## 3. Wilson Score 95% Confidence Intervals & Effect Size
- **Baseline (Task-Level):** Point Estimate = $35.0\%$ $\implies$ **95% Wilson CI: [19.4%, 59.9%]**
- **DILS (Task-Level):** Point Estimate = $90.0\%$ $\implies$ **95% Wilson CI: [70.0%, 97.2%]**
- **Baseline (Run-Level):** Point Estimate = $37.5\%$ $\implies$ **95% Wilson CI: [27.6%, 48.6%]**
- **DILS (Run-Level):** Point Estimate = $87.5\%$ $\implies$ **95% Wilson CI: [78.5%, 93.1% Bell]**
- **Effect Size (Cohen's $h$):**
  $$h = 2rcsin(\sqrt{0.90}) - 2rcsin(\sqrt{0.35}) = 2(1.2490) - 2(0.6331) = \mathbf{1.2318}$$
  *(Or over run-level proportions $0.875$ vs $0.375$: $h = 1.1006 pprox \mathbf{1.10}$, Large Effect Size).*
