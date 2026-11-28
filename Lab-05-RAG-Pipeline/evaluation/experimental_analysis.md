# Experimental Analysis – Lab 05

## 1. Overall Comparison

The Basic RAG and Corrective RAG systems were evaluated using six test questions.

| Metric | Basic RAG | Corrective RAG |
|---|---:|---:|
| Correct answers | 2 | 2 |
| Correct abstentions | 1 | 1 |
| Partially correct answers | 3 | 3 |
| Strict accuracy | 50% | 50% |

Strict accuracy counts fully correct answers and correct abstentions as successful outcomes.

## 2. Retry Mechanism Analysis

Out of six test cases, two triggered the retry mechanism (33.3%).

- T02: The initial evidence check returned INSUFFICIENT. After query rewriting and retrieval, the second evidence check returned SUFFICIENT. The system generated an answer.
- T03: Both evidence checks returned INSUFFICIENT. The system correctly abstained.

The retry mechanism recovered sufficient evidence in one of the two retry attempts, giving a retry success rate of 50%.

## 3. Key Findings

- Corrective RAG achieved the same strict accuracy as Basic RAG on this six-question evaluation.
- Corrective RAG improved the result for T06 by covering important submission requirements.
- Basic RAG performed better on T05 because Corrective RAG introduced unsupported inferences.
- Both systems correctly abstained on T03.
- The evidence checker produced a false-positive SUFFICIENT decision for T05.

## 4. Limitations

- The evaluation used only six questions.
- The results may not represent performance on a larger or more diverse dataset.
- The evidence checker depends on an LLM judgement and can incorrectly classify evidence as sufficient.
- Retrieval precision, recall, response latency and computational cost were not systematically measured.
- The experiment does not establish a statistically significant performance difference.

## 5. Conclusion

The experiment demonstrates that Corrective RAG can recover relevant evidence through query rewriting and can abstain when evidence remains insufficient. However, it did not improve overall strict accuracy compared with Basic RAG in this small evaluation. Further testing and improvements to evidence verification are required.
