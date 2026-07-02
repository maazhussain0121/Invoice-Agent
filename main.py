from langchain_openai import AzureChatOpenAI
from langchain.agents import create_agent
from langchain.tools import tool
from dotenv import load_dotenv

import base64
import json
import pandas as pd


load_dotenv()

llm = AzureChatOpenAI(
    azure_deployment="gpt-4.1",
    temperature=0
)
prompt = """
        You are an invoice data extraction agent.

        YOUR ONLY JOB: Read the invoice document or image and return
        a single, valid JSON object. Nothing else.

        ABSOLUTE RULES — never break these:
        - Return ONLY raw JSON. No markdown fences (no ```json).
        No explanation. No preamble. No trailing text. JSON only.
        - All monetary values must be numbers (float), not strings.
        Do NOT include currency symbols inside values.
        - invoice_date must be ISO format: YYYY-MM-DD.
        - currency must be a 3-letter ISO code: "USD", "PKR", "EUR", etc.
        - If a field is absent from the invoice:
            - Use null for optional string fields (notes, vendor_email).
            - Use 0 for numeric fields (tax, if not shown).

        REQUIRED JSON SHAPE — return exactly this structure:
        {
            "vendor_name":    "string — Bill To is vendor_name",
            "invoice_number": "string — as printed on the invoice",
            "invoice_date":   "YYYY-MM-DD",

            "item": "string",
            "quantity":    number (integer),
            "rate":  number (float),
            "amount":  number (float)
       
        }

    """
import json

def evaluation():
    df = pd.read_excel(r"D:\Invoice-Agent\dataset\input.xlsx")
    input_data = df.to_dict(orient="records")

    with open("output.json", "r") as f:
        output_data = json.load(f)

    upper_lookup = {
        str(item["invoice_number"]): item
        for item in input_data
        }
    results = []

    for item in output_data:
        invoice = str(item["invoice_number"]) 
        if invoice not in upper_lookup:
            results.append({
                "invoice": invoice,
                "status": "Not Found"
            })
            continue

        original = upper_lookup[invoice]

        comparison = {
            "invoice": invoice,
            "fields": []
        }

        for key in item:
            comparison["fields"].append({
                "field": key,
                "status": "Match" if item[key] == original.get(key) else "Mismatch",
                "expected": original.get(key),
                "actual": item[key]
            })

        results.append(comparison)

    return results


@tool(description="Validate extracted invoice JSON and check required fields.")
def validate_invoice_tool(invoice_json: str):

    invoice = json.loads(invoice_json)

    errors = []

    required_fields = [
        "vendor_name",
        "invoice_number",
        "invoice_date",
        "item",
        "quantity",
        "rate",
        "amount"
    ]

    for field in required_fields:
        if not invoice.get(field):
            errors.append(f"Missing field: {field}")

    if len(errors) == 0:
        return "all fields are extracted"
    else:
        return errors



def file_to_base64(file_bytes):

    base64_bytes = base64.b64encode(file_bytes)
    
    base64_string = base64_bytes.decode('utf-8')
    
    return base64_string


def agentCreation(file_path: str, mime_type: str, filename: str) -> str:

    encoded_file = file_to_base64(file_path)

    if mime_type.startswith("image/"):
        file_block = {
            "type": "image",
            "base64": encoded_file,
            "mime_type": mime_type,
        }
    else:
        file_block = {
            "type": "file",
            "base64": encoded_file,
            "mime_type": mime_type,
            "filename": filename,
        }

    response = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": "Extract invoice data from this uploaded invoice.",
                        },
                        file_block,
                    ],
                }
            ]
        }
    )

    return response["messages"][-1].content

agent = create_agent(
        model = llm,
        system_prompt=prompt,
        tools = [
            validate_invoice_tool,
        ]

    )




