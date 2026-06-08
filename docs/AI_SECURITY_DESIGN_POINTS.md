# AI Security Design Points

Use these design points while building or reviewing new labs:

- Controls must exist outside the model.
- Every lab should expose a clear trust boundary.
- Authorization must happen before RAG retrieval, tool access, or high-impact action execution.
- Prompt templates are not secure storage.
- Model output is untrusted until validated and encoded.
- MCP surfaces should be treated like APIs with tool-level access control.
- Audit evidence is useful only if it is safe to retain and review.
- The platform should prefer fewer, better scenarios over broad but shallow coverage.
