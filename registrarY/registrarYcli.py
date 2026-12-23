def main():
    def database_name_taker():
        while True:
            database_name=str(input("Enter the name of the database to do the operations:"))
            try:
                with open(f"{database_name}.eL", "r") as file:
                    load(file)
                if database_name!="" and database_name!=" ":
                    return database_name
            except FileNotFoundError:
                print(f"You will have create a new database {database_name} as the file doesnt exist \nand later continue to do operations on it") 
                question1=str(input("do you want to create new database?y/n:"))
                if question1.lower()=="y" or question1.lower()=="yes":
                    with open(f"{database_name}.eL", "w") as file:
                        dump({},file)
                    clear_screen()
                else:
                    clear_screen()
                    continue
                return database_name
            except Exception as e:
                print(f"Error occured\nError name:{e}")
    
    registrarY_text=r"""
                                     __             __                               _____ ___ 
        _______    ____      ____   |__|   ______ _/  |_  _______  _____    _______  \__  |   |
        \_  __ \ _/ __ \    / ___\  |  |  /  ___/ \   __\ \_  __ \ \__  \   \_  __ \  /   |   |
         |  | \/ \  ___/   / /_/  > |  |  \___ \   |  |    |  | \/  / __ \_  |  | \/  \____   |
         |__|     \___  >  \___  /  |__| /____  >  |__|    |__|    (____  /  |__|     / ______|
                      \/  /_____/             \/                        \/            \/       """




    print(registrarY_text,"\n\n")
    database_name=database_name_taker()
    menu = [["(1)", "Create custom Schema"],["(2)", "Add data"],["(3)", "View all"],["(4)", "Search"],["(5)", "Update"],["(6)", "Delete"],["(7)", "Export"],["(8)", "Help"],["(9)", "Exit"]]
    number_for_check=0
    while True:
        print("What do you want to do?\nType Menu for printing menu/Help for Help ")
        if number_for_check==0:
            headers=["Option","Cammand"]
            max_col_width = max(10, screen_size // len(headers))
            print(tabulate(menu,headers,tablefmt="rounded_grid",maxcolwidths=max_col_width))
            number_for_check=1
        option=str(input("Enter your option/command >>>"))
        if option.lower()=="create custom schema" or option=="1":
            clear_screen()
            custom_schema()
        elif option.lower()=="add data" or option=="2":
            clear_screen()
            add_custom_data()
        elif option.lower()=="view all" or option=="3":
            clear_screen()
            view_all()
        elif option.lower()=="search" or option=="4":
            clear_screen()
            primary_key = input(f"Enter primary key to search: ")
            search_database(primary_key)
        elif option.lower()=="update" or option=="5":
            update_database()
        elif option.lower()=="del" or option.lower()=="delete" or option.lower()=="6":
            delete_data_database()
        elif option.lower()=="export" or option.lower()=="7":
            clear_screen()
            database=load_database()
            print("File save successfully")
            export_file_as_excel(database)
        elif option.lower()=="help" or option=="8":
            clear_screen()
            help_data = [






        [1, "Create Custom Schema\n",
        "Design a database structure by specifying a unique primary key \n"
        "and custom field names with their data types (str, int, float). \n"
        "The schema defines the fields available when adding and managing records.\n"],

        [2, "Add Data\n",
        "Insert new records into the active database using its defined schema. \n"
        "Enter a unique primary key and provide values matching the assigned \n"
        "data types. Existing primary keys cannot be reused.\n"],

        [3, "View All\n",
        "Display all records in the active database in a structured table. \n"
        "Column headers are generated from the schema, making records easier \n"
        "to read and compare.\n"],

        [4, "Search\n",
        "Retrieve a specific record by entering its unique primary key \n"
        ". Displays the matching record's primary key, \n"
        "field names, and stored values.\n"],

        [5, "Update\n",
        "Modify the field values of an existing record by entering its \n"
        "primary key. Press ENTER without typing a new value to retain \n"
        "the existing value. Changes are saved to the database file.\n"],

        [6, "Delete\n",
        "Remove a record from the active database using its primary key. \n"
        "The record is displayed before deletion, and confirmation is \n"
        "requested to help prevent accidental data loss.\n"],

        [7, "Export\n",
        "Export the active database records to an Excel (.xlsx) file. \n"
        "The first row contains column headers formatted in bold, followed \n"
        "by the database records. Requires the openpyxl package.\n"],

        [8, "Help",
        "Display this navigation guide, including menu options, feature "
        "descriptions, and supported commands for managing the database."],

        [9, "Exit",
        "Terminate the registrarY session. Database modifications are saved by their respective operations before exiting."]
    ]
            headers = ["Option", "Action", "Description"]
            max_col_width = max(10, screen_size // len(headers))
            print(tabulate(help_data,headers,tablefmt="rounded_grid",maxcolwidths=max_col_width))
        elif option.lower()=="exit" or option=="9":
            clear_screen()
            print("""Kicking you out of the program......
    DONE.""")
            break
        elif option.lower()=="menu" or option=="":
            clear_screen()
            headers=["Option","Cammand"]
            max_col_width = max(10, screen_size // len(headers))
            print(tabulate(menu,headers,tablefmt="rounded_grid",maxcolwidths=max_col_width))
        else:
            clear_screen()
            headers=["Option","Cammand"]
            max_col_width = max(10, screen_size // len(headers))
            print(tabulate(menu,["Option","Cammand"],tablefmt="rounded_grid",maxcolwidths=max_col_width))
            print("input valid option create/search")
        print("#" * 100)
