from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import os
from dotenv import load_dotenv

def load_sheets():
    load_dotenv()
    SPREADSHEET_ID =os.getenv("SPREADSHEET_ID")
    RANGE = os.getenv("RANGE")
    try:
        service = build("sheets", "v4")
        sheet = service.spreadsheets()
        result = (
            sheet.values()
            .get(spreadsheetId=SPREADSHEET_ID, range=RANGE)
            .execute()
        )
        values = result.get("values",[])

        if not values:
            print("No data.")
            return
        print(values)
    except HttpError as err:
        print(err)


if __name__=="__main__":
    load_sheets()

