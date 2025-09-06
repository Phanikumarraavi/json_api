from services.api_client import fetch_api_data
from services.data_merger import merge_data
from utils.csv_writer import save_to_csv
from config import settings
print("main started")
def main(): 
    print("Fetching users...")
    users = fetch_api_data(settings.user_api)
    print(f"feched users {users}")
    todos = fetch_api_data(settings.todoapi)
    print(f"feched todos {todos}")
    merged_df = merge_data(users,todos)
    print(f"Merged rows: {len(merged_df)}")

    save_to_csv(merged_df,settings.output_csv)
    


if __name__ == "__main__":
    main()