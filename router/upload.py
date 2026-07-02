from fastapi import UploadFile, File
from main import agentCreation, validate_invoice_tool, evaluation
from fastapi import APIRouter
import os 
import mimetypes
import json
from db_conn import get_db_connection



router = APIRouter()

conn = get_db_connection()
cur = conn.cursor()


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    pdf_bytes = await file.read()  
    suffix = os.path.splitext(file.filename or "")[1] or ".pdf"
    mime_type = file.content_type or mimetypes.guess_type(file.filename or "")[0]
    filename = file.filename or f"invoice{suffix}"
    

    response = agentCreation(pdf_bytes, mime_type, filename)

    result = validate_invoice_tool.invoke(response)

    response = json.loads(response)

    with open("output.json", "w", encoding="utf-8") as f:
        json.dump([response], f, indent=4)

    eval_result = evaluation()

    cur.execute(
        """INSERT INTO invoices (vendor_name, invoice_number, invoice_date, item, quantity, rate, amount)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """,
        (

            response["vendor_name"],
            response["invoice_number"],
            response["invoice_date"],
            response["item"],
            response["quantity"],
            response["rate"],
            response["amount"],
        )
    )

    conn.commit()

    return {
        "message": "Upload successful", 
        "result": result,
        "evaluation": eval_result
        }



