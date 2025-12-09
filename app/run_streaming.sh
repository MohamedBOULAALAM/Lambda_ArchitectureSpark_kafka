#!/bin/bash
# Script pour lancer le job streaming avec les dépendances Kafka
# Utilise les packages Spark SQL Kafka disponibles dans l'image

/opt/spark/bin/spark-submit \
  --packages org.apache.spark:spark-sql-kafka-0-10_2.13:3.5.0 \
  /app/streaming_job.py

