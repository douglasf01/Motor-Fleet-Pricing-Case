# Hopsworks: Software Engineer & Data Scientist

- Link: https://arbetsformedlingen.se/platsbanken/annonser/31754032 (Platsbanken, ad id 31754032)
- Apply through: email to jobs@hopsworks.ai
- Location: Stockholm (Åsögatan 119), on site, full time, permanent (probation possible)
- Deadline: 2026-12-19
- Contact: jobs@hopsworks.ai
- Language: the ad is in English, so the CV and email are in English

## Process notes

- Checked against the tracker on 2026-11-24: no earlier Hopsworks application.
- Application by email with CV and transcript. The email text is in `email.txt`.
- `Transcript_Douglas_Fernstedt.pdf` is copied from `res/` (printed 2026-11-24, two pages).
- The ad asks for availability of 40 hours a week. The email says full time from January 2027.

## Ad

Both prints are in `pdf_prints/` (2026-11-24): the Platsbanken ad and Hopsworks' AI Lakehouse product page.

- Hopsworks builds a feature store and an end-to-end ML platform (the AI Lakehouse): real-time feature
  serving, a Python-native query engine, point-in-time joins ("time travel") for reproducible training
  data, RAG and instruction datasets for fine-tuning, fine-grained access control.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Bachelor's or master's in computer science (completed or in progress) | **Partly.** MSc mathematical statistics in progress, BSc mathematics. CS courses: Databases, Imperative Programming with Basic Object-orientation, Programming with Python |
| Interest in distributed systems, databases, machine learning | Profile. RAG data pipeline (SQLite, BigQuery), PostgreSQL datasets at Himode, multi-GPU training, Kubernetes cluster |
| Good knowledge of Java | **Partly.** The Drawing Program (Java Swing, MVC, tests). Java in the skills row |
| Scala and Python (plus) | Python throughout. No Scala |
| Available 40 hours a week | Profile ("available full time"), email |
| Fluent English | Languages row |
| Product fit: point-in-time correctness | RAG bullet 2 (as-of date in every search and SQL query), thesis on point-in-time data |
| Product fit: datasets for fine-tuning, RAG | Himode bullet 1, the RAG assistant |
| Product fit: real-time data | Live stock prices (WebSocket stream into SQLite) |

## How the CV was tailored

One page, ordered Experience, Projects, Education, Skills:

- Profile: data systems meeting ML (point-in-time pipelines, training data for fine-tuning, dataset to running service).
- Himode leads with building datasets from PostgreSQL for fine-tuning, which matches their instruction-dataset feature.
- The RAG assistant is told as a data system: ingestion pipeline, point-in-time filtering, BigQuery, read-only SQL.
- Live stock prices (real-time pipeline), the Drawing Program (the Java evidence), NATO (ML), the home
  Kubernetes cluster (distributed systems).
- MSc lists Databases and the programming course first. Thesis framed around point-in-time data.
- Left out: TabPFN, MCP server, password manager, forecasting, coursework, tutoring.

## Notes

- The course Imperative Programming with Basic Object-orientation does not say which language it used, so the
  CV does not claim Java for it. If it was Java, the email could say so.
- My wording, for Douglas to check:
  - Email: "Point-in-time correctness and getting data into a shape that models can use is the kind of work
    I want to keep doing."
  - CV profile: "Interested in where data systems and machine learning meet".

## Log

- 2026-11-24: created, CV built (one page), email written, transcript copied
- 2026-11-24: applied (sent by email to jobs@hopsworks.ai with CV and transcript (text in email.txt))
