# from langgraph.checkpoint.postgres import PostgresSaver
# import psycopg
# from checkpointer import DATABASE_URL

# # Connect using your DB URI
# with psycopg.Connection.connect(DATABASE_URL) as conn:
#     checkpointer = PostgresSaver(conn)
    
#     # Retrieve history for a specific thread
#     config = {"configurable": {"thread_id": "1"}}
#     state = checkpointer.get(config)
    
#     # Print the messages
#     for msg in state['channel_values']['messages']:
#         print(f"{msg.type.upper()}: {msg.content}")


fruits = ['apple', 'banana', 'dragon fruit', 'watermelon']

print(fruits[-3:])