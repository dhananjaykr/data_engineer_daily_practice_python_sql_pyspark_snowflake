from pyspark.sql import SparkSession

# Spark session create karo
spark = SparkSession.builder \
    .appName("LocalPySparkDemo") \
    .getOrCreate()

# Sample data load
data = [("Akash", 5000), ("Ravi", 7000), ("Neha", 6000)]
df = spark.createDataFrame(data, ["name", "salary"])

# Transform
df_filtered = df.filter(df.salary > 5500)

# Show
df_filtered.show()

# Save output
df_filtered.write.mode("overwrite").csv("output/salary_gt_5500")

spark.stop()
