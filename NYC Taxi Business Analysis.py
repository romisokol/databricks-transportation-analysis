# Databricks notebook source
# MAGIC %md
# MAGIC NYC Taxi Business Analysis
# MAGIC Objective: Analyze NYC taxi trip data to identify high-volume pickup locations, revenue patterns, and differences in average fares across NYC.

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM samples.nyctaxi.trips
# MAGIC LIMIT 100;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC   CAST(pickup_zip AS STRING) AS pickup_zip,
# MAGIC   COUNT(*) AS number_of_trips,
# MAGIC   ROUND(AVG(fare_amount), 2) AS average_fare,
# MAGIC   ROUND(SUM(fare_amount), 2) AS total_fare_revenue
# MAGIC FROM samples.nyctaxi.trips
# MAGIC GROUP BY pickup_zip
# MAGIC ORDER BY total_fare_revenue DESC
# MAGIC LIMIT 15;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC   pickup_zip,
# MAGIC   COUNT(*) AS number_of_trips
# MAGIC FROM samples.nyctaxi.trips
# MAGIC GROUP BY pickup_zip
# MAGIC ORDER BY number_of_trips DESC
# MAGIC LIMIT 15;

# COMMAND ----------

# MAGIC %md
# MAGIC Initial findings:
# MAGIC Certain pickup ZIP codes generate significantly more trip volume and fare revenue than others. High-volume locations are not always the locations with the highest average fares, suggesting that revenue performance depends on both trip frequency and fare size.

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC   pickup_zip,
# MAGIC   ROUND(AVG(fare_amount), 2) AS average_fare
# MAGIC FROM samples.nyctaxi.trips
# MAGIC GROUP BY pickup_zip
# MAGIC HAVING COUNT(*) >= 10
# MAGIC ORDER BY average_fare DESC
# MAGIC LIMIT 15;

# COMMAND ----------

# MAGIC %md
# MAGIC Insight: Average fares vary considerably across pickup locations. Some ZIP codes generate higher-value trips even if they are not necessarily the highest-volume locations.