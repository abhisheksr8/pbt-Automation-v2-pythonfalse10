from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from automationpbtno_v2pythonfalse10.config.ConfigStore import *
from automationpbtno_v2pythonfalse10.functions import *
from prophecy.utils import *
from automationpbtno_v2pythonfalse10.graph import *

def pipeline(spark: SparkSession) -> None:
    df_s3_source_dataset = s3_source_dataset(spark)
    create_lookup_table(spark, df_s3_source_dataset)
    df_execute_sql_query = execute_sql_query(spark, df_s3_source_dataset)
    df_reformat_customer_info = reformat_customer_info(spark, df_s3_source_dataset)
    df_log_execution_success = log_execution_success(spark, df_reformat_customer_info)

def main():
    spark = SparkSession.builder.enableHiveSupport().appName("AutomationPBT_v2-pythonfalse10").getOrCreate()
    Utils.initializeFromArgs(spark, parse_args())
    spark.conf.set("prophecy.metadata.pipeline.uri", "pipelines/AutomationPBTNo_v2-pythonfalse10")
    spark.conf.set("spark.default.parallelism", "4")
    spark.conf.set("spark.sql.legacy.allowUntypedScalaUDF", "true")
    registerUDFs(spark)
    
    MetricsCollector.instrument(spark = spark, pipelineId = "pipelines/AutomationPBTNo_v2-pythonfalse10", config = Config)(
        pipeline
    )

if __name__ == "__main__":
    main()
