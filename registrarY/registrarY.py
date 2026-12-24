from json import dump,load,JSONDecodeError
from os import name as os_name
from os import get_terminal_size
from subprocess import run as sub_run
from tabulate import tabulate
from storage import dump_database as dumb_database

__lazy_modules__ = ["openpyxl","subprocess","os"]

screen_size=get_terminal_size().columns

database_name=""

registrarY_text=r"""
                                 __             __                               _____ ___ 
    _______    ____      ____   |__|   ______ _/  |_  _______  _____    _______  \__  |   |
    \_  __ \ _/ __ \    / ___\  |  |  /  ___/ \   __\ \_  __ \ \__  \   \_  __ \  /   |   |
     |  | \/ \  ___/   / /_/  > |  |  \___ \   |  |    |  | \/  / __ \_  |  | \/  \____   |
     |__|     \___  >  \___  /  |__| /____  >  |__|    |__|    (____  /  |__|     / ______|
                  \/  /_____/             \/                        \/            \/       """

def set_database_name(name):
    global database_name
    database_name=name
def dump_database(database):
    dumb_database(database,database_name)

def load_database():
    try:
        with open(f"{database_name}.eL", "r") as file:
            k=load(file)
            if k==None:
                return {}
            else:
                return k
    except FileNotFoundError as e:
        print(f"Database file not found: {e}")
    except JSONDecodeError:
        print("Schema file is corrupted.")
        return {}

def load_custom_schema():
    try:
        with open(f"custom_schema-{database_name}.eLs", "r") as file:
            content = load(file)
            if content==None:
                return {}
            else:
                return content
    except FileNotFoundError as e:
        print(f"Database file not found: {e}")
    except JSONDecodeError:
        print("Schema file is corrupted.")
        return {}


def table_loader(database,num,primary_key):
    schema=load_custom_schema()
    headers=[]
    rows=[]
    if num=="all":
        for i,j in schema.items():
            headers.append(i)
            headers.extend(j.keys())
        for a,b in database.items():
            rown=[a]
            for k,v in b.items():
                rown.append(v)
            rows.append(rown)
        return headers,rows
    elif num=="single":
        if primary_key in database:
            record = database[primary_key]
            for i,j in schema.items():
                headers.append(i)
                headers.extend(j.keys())
            rows = [[primary_key] + list(record.values())]
        return headers,rows



def clear_screen():
    if os_name=="nt":
        sub_run(['cls'],shell=True)
    else:
        sub_run(['clear'])
    print(registrarY_text)

def custom_schema():
    primary_key=input("Enter unique primary key field:")
    fields=input("enter fields with data type(example name;str,age;int,gender;str):")
    schema={}
    schema[primary_key] = {}
    for i in fields.split(","):
        field_name, data_type = i.split(";",1)
        schema[primary_key][field_name] = data_type
    print("Custom schema created:",schema)
    with open(f"custom_schema-{database_name}.eLs", "w") as file:
        dump(schema,file)

def add_custom_data():
    try:
        schema=load_custom_schema()
        if len(schema)==0:
            print("No schema found. Please create a custom schema first.")
            return
        for key,value in schema.items():
            primary_key_name=key
        schema_lengths =len(schema[primary_key_name])
        num_entry=int(input("Enter the number of entries you want to add: "))
        try:
            database=load_database()
        except FileNotFoundError:
            database = {}
        if num_entry <= 0:
            print("Please enter a positive number of entries.")
        else:
            for i in range(num_entry):
                primary_key = input(f"Enter {primary_key_name} for entry number{i + 1}: ")
                if primary_key in database:
                    print("Primary key already exists you cannot add it to")
                else:
                    database[primary_key] = {}
                    for j in range(schema_lengths):
                        field_name = list(schema[primary_key_name].keys())[j]
                        data_type = schema[primary_key_name][field_name]
                        if data_type == "str":
                            value = input(f"Enter {field_name} (string): ")
                        elif data_type == "int":
                            value = int(input(f"Enter {field_name} (integer): "))
                        elif data_type == "float":
                            value = float(input(f"Enter {field_name} (float): "))
                        else:
                            print(f"Unsupported data type: {data_type}")
                            continue
                        database[primary_key][field_name] = value      
        dump_database(database)
    except FileNotFoundError:
        print("scheme not found/error ") 
    except ValueError:
        print("type anly the assigned datatypes")
    except OSError as e:
        print(f"{e} has occured\nPlease allow your antivirus to make changes to a purticuular file/folder")
    except Exception as e:
        print(f"Error occured\nError name:{e}")

def view_all():
    database = load_database()
    headers,rows=table_loader(database,"all","")
    if len(headers)==0:
        print("No schema found. Please create a custom schema first.")
        return
    max_col_width = max(10, screen_size // len(headers))
    print(tabulate(rows,headers,tablefmt="rounded_grid",maxcolwidths=max_col_width))
def search_database(primary_key):
    database=load_database()

    if primary_key in database:
        headers,table_list=table_loader(database,"single",primary_key)
        if len(headers)==0:
            print("No schema found. Please create a custom schema first.")
            return
        for i,j in enumerate(table_list):
            if primary_key in j:
                max_col_width = max(10, screen_size // len(headers))
                print(tabulate([table_list[i]],headers,tablefmt="rounded_grid",maxcolwidths=max_col_width))
    else:
        print("Primary Key",primary_key,"not found in the database")

def update_database():
    database=load_database()
    
    primary_key = input(f"Enter primary key to search: ")
        
    if primary_key in database:
        search_database(primary_key)
        print("Enter the new details to update the database or press ENTER KEY to keep the original values")
        for field_name, value in database[primary_key].items():
            schema=load_custom_schema()
            if len(schema)==0:
                print("No schema found. Please create a custom schema first.")
                return
            for ii in schema.keys():
                primary_key_name=ii
            datatype=schema[primary_key_name][field_name]
            while True:
                new_value = input(f"      {field_name} (current value: {value}): ")
                if new_value=="":
                    break
                try:
                    if datatype=="int" and new_value!="":
                        database[primary_key][field_name] = int(new_value)
                        break
                    elif datatype=="float" and new_value!="":
                        database[primary_key][field_name] = float(new_value)
                        break
                    elif (datatype=="str" or datatype=="string") and new_value!="":
                        database[primary_key][field_name] = str(new_value)
                        break
                except ValueError:
                    print(f"Invalid value! Expected data type: {datatype}")
        with open(f"{database_name}.eL", "w") as file:
            dump(database,file)
        print("Database Updated\nCurrent Table:")
        search_database(primary_key)
    else:
        print("Primary Key",primary_key,"not found in the database")

def delete_data_database():
    database=load_database()
    primary_key=str(input("enter the primary key of the desired to delete:"))
    if primary_key in database:
        search_database(primary_key)
        yn=input(f"do you want to delete {primary_key} y/n:")
        if yn.lower()=="y" or yn.lower()=="yes":
            del database[primary_key]
            dump_database(database)
            print("Deletion done")
        else:
            print("deletion abandoned")
    else:
        print("Primary key not found")
def export_file_as_excel(database):
    from openpyxl import Workbook as workbook       #lazy
    wbk=workbook()
    wak=wbk.active
    wak.title=f"{database_name}"
    headers,rows=table_loader(database,"all","")
    wak.append(headers)
    for i in rows:
        wak.append(i)
    from openpyxl.styles import Font
    for cell in wak[1]:
        cell.font = Font(bold=True)
    wbk.save(f"{database_name}.xlsx") 

if __name__=="__main__":
    from registrarYcli import main
    main();