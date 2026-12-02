# Lab 05 – Experimental Analysis

## 1. Experimental Overview

Basic RAG and Corrective RAG were evaluated using six university-related test questions (T01–T06). The experiment examined answer correctness, evidence verification, retry retrieval and the system's ability to abstain when sufficient information was unavailable.

## 2. Overall Performance Comparison

| Evaluation Metric | Basic RAG | Corrective RAG |
|---|---:|---:|
| Correct answers | 2 | 1 |
| Correct abstentions | 1 | 1 |
| Mostly correct answers | 0 | 1 |
| Partially correct answers | 3 | 3 |
| **Strict accuracy** | **50%** | **33.3%** |

Strict accuracy counts fully correct answers and correct abstentions as successful outcomes.

**Calculations:**
- Basic RAG: (2 + 1) / 6 × 100 = 50%
- Corrective RAG: (1 + 1) / 6 × 100 = 33.3%

## 3. Retry Mechanism Analysis

Two of the six test cases triggered the corrective retrieval retry mechanism.

| Test Case | Initial Evidence | Retry Evidence | Outcome |
|---|---|---|---|
| T02 | INSUFFICIENT | SUFFICIENT | Answer generated |
| T03 | INSUFFICIENT | INSUFFICIENT | Abstained |

The retry mechanism recovered sufficient evidence in one of two attempts, achieving a 50% retry success rate.

## 4. Key Findings

- Basic RAG achieved higher strict accuracy than Corrective RAG.
- Corrective RAG successfully recovered evidence for T02 through query rewriting and retry retrieval.
- Both systems correctly abstained on T03 when the requested information was unavailable.
- Corrective RAG improved T06 from `PARTIALLY_CORRECT` to `MOSTLY_CORRECT`, but incorrectly presented GitHub as the only permitted platform.
- Basic RAG performed better on T05 because Corrective RAG introduced unsupported inferences about implementation technologies.
- The evidence checker produced a false-positive `SUFFICIENT` decision for T05.

## 5. Limitations

- The evaluation dataset contained only six questions.
- LLM-based evidence verification could produce incorrect decisions.
- Retrieval precision and recall were not systematically measured.
- Response latency and computational costs were not evaluated.
- The results do not establish a statistically significant performance difference.
- Evaluation relied on manual assessment and selected reference answers.

## 6. Conclusion

Corrective RAG demonstrated useful evidence-recovery and abstention capabilities. However, it did not improve overall strict accuracy compared with Basic RAG in this experiment. The results highlight the importance of reliable evidence verification, larger evaluation datasets and systematic performance measurements.