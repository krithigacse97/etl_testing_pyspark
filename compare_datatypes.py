from pyspark.sql import SparkSession

def compare_datatypes(source_df, target_df):
    """
    Compares the datatypes of columns present in both source and target DataFrames.
    Outputs a report of matching datatypes, mismatches, and missing columns.
    
    Args:
        source_df (DataFrame): The source PySpark DataFrame.
        target_df (DataFrame): The target PySpark DataFrame.
        
    Returns:
        dict: A dictionary containing the comparison results.
    """
    # Extract schema details as dictionaries {column_name: datatype_string}
    # Converting to lower case is optional, but good for case-insensitive comparison
    source_schema = {field.name.lower(): field.dataType.simpleString() for field in source_df.schema.fields}
    target_schema = {field.name.lower(): field.dataType.simpleString() for field in target_df.schema.fields}
    
    source_cols = set(source_schema.keys())
    target_cols = set(target_schema.keys())
    
    common_cols = source_cols.intersection(target_cols)
    missing_in_target = source_cols - target_cols
    missing_in_source = target_cols - source_cols
    
    mismatches = {}
    matches = []
    
    for col in common_cols:
        if source_schema[col] != target_schema[col]:
            mismatches[col] = {
                "source_type": source_schema[col],
                "target_type": target_schema[col]
            }
        else:
            matches.append(col)
            
    print("="*50)
    print("--- Datatype Comparison Report ---")
    print("="*50)
    print(f"Total Columns in Source: {len(source_cols)}")
    print(f"Total Columns in Target: {len(target_cols)}")
    print(f"Common Columns: {len(common_cols)}\n")
    
    if mismatches:
        print("❌ Datatype Mismatches Found:")
        for col, types in mismatches.items():
            print(f"  - Column '{col}': Source = {types['source_type']}, Target = {types['target_type']}")
    else:
        print("✅ All common columns have matching datatypes.")
        
    print("\n--- Column Availability ---")
    if missing_in_target:
        print(f"⚠️ Columns missing in Target: {', '.join(missing_in_target)}")
    else:
        print("✅ No columns missing in Target.")
        
    if missing_in_source:
        print(f"⚠️ Columns missing in Source: {', '.join(missing_in_source)}")
    else:
        print("✅ No columns missing in Source.")
    print("="*50)
        
    return {
        "matches": matches,
        "mismatches": mismatches,
        "missing_in_target": list(missing_in_target),
        "missing_in_source": list(missing_in_source)
    }

if __name__ == "__main__":
    # Initialize SparkSession for testing the script
    spark = SparkSession.builder.appName("DatatypeComparisonTesting").getOrCreate()
    
    # 1. Create dummy Source DataFrame
    source_data = [
        (1, "Alice", 25.5, True, "2023-01-01"), 
        (2, "Bob", 30.0, False, "2023-01-02")
    ]
    source_columns = ["id", "name", "salary", "is_active", "join_date"]
    # source_df = spark.table("tableName")
    source_df = spark.createDataFrame(source_data, source_columns)
    
    # Let's cast join_date to actual date type for the source
    source_df = source_df.withColumn("join_date", source_df.join_date.cast("date"))

    # 2. Create dummy Target DataFrame with intentional differences
    target_data = [
        (1, "Alice", 25, "Y", "2023-01-01", "HR"), 
        (2, "Bob", 30, "N", "2023-01-02", "IT")
    ]
    # 'salary' is long, 'is_active' is string, missing 'name', extra 'department'
    target_columns = ["id", "name", "salary", "is_active", "join_date", "department"]
    target_df = spark.createDataFrame(target_data, target_columns)
    
    # Run comparison
    results = compare_datatypes(source_df, target_df)
    
    spark.stop()
