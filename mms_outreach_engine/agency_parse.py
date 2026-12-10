# LATER WE ARE GOING TO ADD FLOW LOGGING TO THIS PROJECT. WE WILL ADD LOGS LIKELY EITHER IN TERMINAL OR IN A SEPARATELY GENERATED CSV FEATURING EACH LOG
import os
import csv
import pandas as pd

# First we need to rename the file inside the directory 'Uploaded CSVs' so the rest of our parsing engine could work.
# Apollo automatically names their csv's "apollo_contacts.csv" which can get messy when renaming, we want to simplify to "contacts.csv"

# These global variables rename any file in Uploaded CSVs to "uploaded_contacts.csv" so that they can be worked
folder_path = "../Uploaded CSVs/"
all_files = os.listdir(folder_path)
# This syntax filters the list to only keep files ending in '.csv'
csv_files = [file for file in all_files if file.endswith(".csv")]
if csv_files: # Later we might change this, however as of now the next function we are about to write looks for the first file in uploaded csv to rename. Later when we build the UI we will likely use a file-uploading library of some sorts to connect file upload automatically to the "Uploaded CSVs" folder
    # Later, at the end of all of our sequences, we will likely have an OS (Operating System) function that moves Uploaded CSVs to other storage in order ensure our Uploaded CSV folder receives one file at a time.
    found_file = csv_files[0]

old_folder_path = os.path.join(folder_path, found_file)
new_folder_path = os.path.join(folder_path, "uploaded_contacts.csv")

# Check that a previous path does not already exist

if os.path.exists(new_folder_path):
    os.remove(new_folder_path)

os.rename(old_folder_path, new_folder_path)

# Creates a usable variable for the renamed CSV code
file_path = "Uploaded CSVs/uploaded_contacts.csv"
df = pd.read_csv(file_path)


def clean_contacts():
    global df # Set DF to a global variable inside the function. Everytime we call df, we are calling the pd.read_csv(file_path) function from the csv module"columns to keep"
    columns_to_keep = ["First Name", "Last Name", "Email", "Company Name for Emails", "Company City"]
    df = df[columns_to_keep] #Here, we call df and pass it through columns_to_keep, the variable reads the csv and decides which columns to keep out of them
    df.to_csv("Uploaded CSVs/uploaded_contacts.csv", index=False)

cleaned_request = input("Would you like to clean the contacts? ").lower()

if cleaned_request == "yes":
    clean_contacts()

# We need to simplify the names of all the companies in order to make the email seem more human and less automated

def shorten_name():
    rows = []

# We will use a list of common company aliases in order to make sure we accommodate for most possible companies

    removable_words = [
        "Enterprises",
        "Enterprise",
        "LLC",
        "Academy",
        "Training",
        "Company",
        "Bootcamp",
        "Software",
        "Consulting",
        "Ltd"
    ]

    with open(file_path, "r", newline="") as csvfile:
        reader = csv.DictReader(csvfile)
        field_names = reader.fieldnames # Field names is representative of "Columns" and is from the csv library

        for row in reader:
            company = row["Company Name for Emails"]

            for word in removable_words:
                company = company.replace(word, "")

            row["Company Name for Emails"] = company.strip() # Safeguard to make sure there is no whitespace
            rows.append(row) # Append the cleaned company name to the empty rows list above, that we will then append back in columns, with each index in rows = [] as its own new row for Company Name for Emails 

# Now we open the new CSV using the writer function so we can then write the rows from rows = [] back into the column spaces. We will likely need to call the fieldnames function from csv again
    with open(file_path, "w", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=field_names)
        writer.writeheader() # Ensuring that the header itself "Company Name for Emails" does not turn into a row itself, we must use the writeheader function to "hardcode" for lack of a better term, a header at the top of the column
        writer.writerows(rows) # Write the cleaned names from the list back into the csv using the writerows function

name_change_request = input("Would you like to change the names for your companies? ").lower()

if name_change_request == "yes":
    shorten_name()


