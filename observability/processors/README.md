# processors

processors:
telemetry mutation layer

purpose:
transform signals between ingestion and export

runtime:
executed during pipeline processing in declared order

dependency:
requires upstream receivers

future:
redaction; sampling; normalization; attribute mutation

failure:
signals exported without transformation
