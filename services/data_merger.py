import pandas as pd
def merge_data(usersx, todosy):
    df_users =pd.DataFrame(usersx)
    df_todos = pd.DataFrame(todosy)
    print("user columns",df_users.columns.to_list())
    print("todo columns",df_todos.columns.to_list())
    merged_df = pd.merge(df_todos,df_users,left_on="userId",right_on="id",suffixes=("_todo","_user"))
    return merged_df