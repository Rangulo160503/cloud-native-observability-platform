# processor

processor:
backend signal mutation boundary

purpose:
normalize/enrich/dedupe batches post-accept

runtime:
between acceptor and writer

dependency:
acceptor gRPC/HTTP stream

future:
PII redaction; metric aggregation; trace indexing prep

failure:
raw payloads hit writer unprocessed
