# Experimental Analysis – Lab 05

## 1. Overall Comparison

The Basic RAG and Corrective RAG systems were evaluated using six test questions (T01–T06).

| Metric | Basic RAG | Corrective RAG |
|---|---:|---:|
| Correct answers | 2 | 1 |
| Correct abstentions | 1 | 1 |
| Mostly correct answers | 0 | 1 |
| Partially correct answers | 3 | 3 |
| Strict accuracy | 50% | 33.3% |

Strict accuracy counts fully correct answers and correct abstentions as successful outcomes. Mostly correct and partially correct answers are not counted as fully successful.

The strict accuracy calculations are:

- **Basic RAG:** (2 correct answers + 1 correct abstention) / 6 × 100 = 50%
- **Corrective RAG:** (1 correct answer + 1 correct abstention) / 6 × 100 = 33.3%

## 2. Retry Mechanism Analysis

Out of six test cases, two triggered the corrective retrieval retry mechanism (33.3%).

- **T02:** The initial evidence check returned INSUFFICIENT. After query rewriting and retrieval, the second evidence check returned SUFFICIENT, allowing the system to generate an answer.
- **T03:** Both evidence checks returned INSUFFICIENT. The system correctly abstained because the requested hostel accommodation fee was not available in the retrieved evidence.

The retry mechanism recovered sufficient evidence in one of the two retry attempts, giving a retry success rate of 50%.


## 3. Key Findings

- Basic RAG achieved 50% strict accuracy, while Corrective RAG achieved 33.3% on the six-question evaluation dataset.
- Corrective RAG improved the T06 result from `PARTIALLY_CORRECT` to `MOSTLY_CORRECT` by covering more of the important submission requirements. However, it incorrectly presented GitHub as the only permitted platform.
- Basic RAG performed better on T05 because Corrective RAG introduced unsupported inferences about implementation technologies.
- Both systems correctly abstained on T03 when the requested information was unavailable.
- The evidence checker produced a false-positive `SUFFICIENT` decision for T05, demonstrating that evidence verification is not always reliable.
- The retry mechanism successfully recovered sufficient evidence for T02 but could not recover evidence for T03.


## 4. Limitations

- The evaluation used only six questions, which is a small dataset.
- The results may not represent performance on a larger or more diverse set of university-related questions.
- The evidence checker relies on an LLM judgement and can incorrectly classify evidence as sufficient.
- Retrieval precision, retrieval recall, response latency and computational cost were not systematically measured.
- The experiment does not establish a statistically significant performance difference between the two approaches.
- The evaluation depends on the selected reference answers and the manual assessment of generated responses.

## 5. Conclusion

The experiment demonstrates that Corrective RAG can improve retrieval through query rewriting and retry mechanisms. It successfully recovered sufficient evidence for one test case and correctly abstained when evidence remained insufficient.

However, Corrective RAG did not improve overall strict accuracy compared with Basic RAG in this six-question evaluation. The T05 result also highlights the risk of false-positive evidence verification and unsupported answer generation.

Further evaluation using a larger dataset, stronger evidence verification and measurements of retrieval quality, response latency and computational cost would be required to determine the overall effectiveness of the proposed approach.