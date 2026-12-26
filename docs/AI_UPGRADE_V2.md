# Kungen Knowledge Intelligence Upgrade v2

**Role:** evidence-backed discovery and synthesis across the Kungen research/documentation corpus.

## Target experience

- Semantic and lexical retrieval across verified, proposal, analysis, raw and archive slices without mixing their trust levels.
- Query expansion that preserves the user's exact question and exposes synonyms/related concepts.
- Cross-document entity, concept, date and dependency extraction with source-span references.
- Revision-aware summaries, contradiction candidates and duplicate-document detection.
- Research brief generation with inline citations, unresolved questions and an explicit evidence inventory.
- Human-approved taxonomy and metadata suggestions, never silent rewriting of the source corpus.

## Trust model

The corpus remains the source of truth. A model-generated summary is a derived view, not a new source. Every statement should link to the source revision and span that supports it. Raw and unverified material must be visibly distinguished from verified findings. An absence of search results is not proof that a claim is false or absent.

## Retrieval and evaluation

Use hybrid lexical/vector retrieval, metadata filters, document-structure-aware chunking and reranking. Store embeddings with model ID/version/digest and rebuild them when the embedding model changes. Measure recall@k, nDCG, citation precision, unsupported-claim rate, duplicate detection precision and index freshness. Test conflicting sources, OCR noise, outdated documents, prompt injection in source files and multilingual queries.

## Privacy and maintenance

Keep local indexing as the default. Exclude secrets, private identifiers and files whose license or access policy disallows indexing. Maintain deletion/re-index behavior and source hashes. AI suggestions enter a proposal queue and require review before changing verified slices.

## Delivery

P1 hybrid retrieval with source spans; P2 evidence-grounded synthesis; P3 contradiction and revision analysis; P4 incremental indexing and corpus quality dashboard.