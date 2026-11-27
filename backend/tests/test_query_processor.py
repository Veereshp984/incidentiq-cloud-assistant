from app.services.query_processor import preprocess_query

question = "What causes CrashLooBackOff in kubernetes?"

processed_query = preprocess_query(question)


print("Original Query:", question)
print("Processed Query:", processed_query)

