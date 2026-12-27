#It reads two CSV datasets, converts them into Spark DataFrames, joins them using user_id, and calculates each user's minimum, average and maximum speed.
from pyspark.sql import functions as F
from pathlib import Path
from spark_session import create_spark_session


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"


def load_dataframes(spark):

    users_df = (
        spark.read
        .option("header", True)
        .option("inferSchema", True)
        .csv(str(DATA_DIR / "users.csv"))
    )

    speed_df = (
        spark.read
        .option("header", True)
        .option("inferSchema", True)
        .csv(str(DATA_DIR / "speed_records.csv"))
    )

    return users_df, speed_df


if __name__ == "__main__":

    spark = create_spark_session()

    users_df, speed_df = load_dataframes(spark)

    # Display Users DataFrame
    print("\n========== USERS DATAFRAME ==========")
    users_df.printSchema()
    users_df.show(10, truncate=False)

    # Display Speed Records DataFrame
    print("\n========== SPEED RECORDS DATAFRAME ==========")
    speed_df.printSchema()
    speed_df.show(10, truncate=False)

    print("\nTotal users:", users_df.count())
    print("Total speed records:", speed_df.count())

    # JOIN BOTH DATAFRAMES
    joined_df = users_df.join(
        speed_df,
        on="user_id",
        how="inner"
    )

    print("\n========== JOINED DATAFRAME ==========")
    joined_df.show(10, truncate=False)

    # USER-WISE SPEED ANALYTICS
    user_speed_summary = (
        joined_df
        .groupBy("user_id", "user_name", "city")
        .agg(
            F.min("speed_kmh").alias("minimum_speed"),
            F.avg("speed_kmh").alias("average_speed"),
            F.max("speed_kmh").alias("maximum_speed"),
            F.count("speed_kmh").alias("total_records")
        )
        .withColumn("average_speed", F.round("average_speed", 2))
        .orderBy("user_id")
    )

    print("\n========== USER-WISE SPEED ANALYTICS ==========")
    user_speed_summary.show(20, truncate=False)

    spark.stop()