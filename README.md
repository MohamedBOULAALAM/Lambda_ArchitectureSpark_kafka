# Atelier : Architecture Lambda avec Spark et Kafka

Cet atelier implémente une architecture Lambda simplifiée pour le traitement de données en temps réel et batch.

## Structure du projet

```
atelier-lambda/
├── docker-compose.yml      # Configuration Docker pour Kafka et Spark
├── app/
│   ├── datasets/
│   │   └── transactions.json    # Données historiques
│   ├── batch_job.py             # Batch Layer - Traitement des données historiques
│   ├── streaming_job.py         # Speed Layer - Traitement en temps réel
│   ├── serving_layer.py         # Serving Layer - Fusion des résultats
│   └── batch_output/            # Sortie de la Batch Layer
└── README.md
```

## Architecture Lambda

L'architecture Lambda comprend trois couches :

1. **Batch Layer** : Traite toutes les données historiques et produit des résultats précis
2. **Speed Layer** : Traite les nouvelles données en temps réel et produit des résultats rapides
3. **Serving Layer** : Combine les résultats des deux couches pour fournir une vue finale

## Prérequis

- Docker et Docker Compose installés
- Connaissances de base sur Spark et Kafka

## Installation et démarrage

1. Démarrer les conteneurs :
```bash
docker compose up -d
```

2. Vérifier que les conteneurs tournent :
```bash
docker ps
```

## Utilisation

### 1. Batch Layer - Traitement des données historiques

Exécuter le job batch :
```bash
docker exec -it spark /opt/spark/bin/spark-submit /app/batch_job.py
```

Ce job :
- Lit les données historiques depuis `app/datasets/transactions.json`
- Calcule les agrégations par client
- Sauvegarde les résultats dans `app/batch_output/`

### 2. Speed Layer - Traitement en temps réel

#### Créer le topic Kafka :
```bash
docker exec -it kafka kafka-topics.sh --create --topic real-time-orders --bootstrap-server kafka:9092
```

#### Vérifier le topic :
```bash
docker exec -it kafka kafka-topics.sh --list --bootstrap-server kafka:9092
```

#### Lancer le producteur Kafka :
```bash
docker exec -it kafka kafka-console-producer.sh --topic real-time-orders --bootstrap-server kafka:9092
```

Envoyer des messages JSON (un par ligne) :
```json
{"customer":"Ali","amount":80}
{"customer":"Mounir","amount":200}
{"customer":"Sara","amount":40}
```

#### Exécuter le job streaming :
```bash
docker exec -it spark /opt/spark/bin/spark-submit --packages org.apache.spark:spark-sql-kafka-0-10_2.13:3.5.0 /app/streaming_job.py
```

Ou utiliser le script :
```bash
docker exec -it spark bash /app/run_streaming.sh
```

Le job affiche les agrégations en temps réel dans la console.

### 3. Serving Layer - Fusion des résultats

Exécuter la Serving Layer :
```bash
docker exec -it spark python /app/serving_layer.py
```

Cette couche combine les résultats batch et streaming pour produire une vue finale.

## Exercices proposés

1. Modifier `batch_job.py` pour n'inclure que les clients dont la somme des montants est supérieure à 200
2. Modifier `streaming_job.py` pour ignorer les transactions dont `amount < 100`
3. Adapter `serving_layer.py` pour écrire la vue finale dans un fichier JSON `serving_view.json`

## Notes

- Dans un système réel, la Serving Layer pourrait être une base NoSQL, Redis, ou une API
- Cette implémentation est simplifiée pour des besoins pédagogiques
- L'architecture Lambda présente des limites : double pipeline, complexité de maintenance, coûts

