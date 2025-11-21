from langchain.tools import tool
from simple_salesforce import Salesforce
import os
from dotenv import load_dotenv

load_dotenv()

def get_salesforce_client():
    return Salesforce(
        username=os.getenv("SALESFORCE_USERNAME"),
        password=os.getenv("SALESFORCE_PASSWORD"),
        security_token=os.getenv("SALESFORCE_TOKEN"),
        domain=os.getenv("SALESFORCE_DOMAIN")
    )

@tool
def create_salesforce_case(subject: str, description: str, email: str) -> dict:
    """
    Creates a support case in Salesforce.
    """
    try:
        sf = get_salesforce_client()
        # First find Contact by email
        query = f"SELECT Id FROM Contact WHERE Email = '{email}'"
        results = sf.query(query)
        contact_id = None
        if results['totalSize'] > 0:
            contact_id = results['records'][0]['Id']
        
        case_data = {
            'Subject': subject,
            'Description': description,
            'Origin': 'Web',
            'Status': 'New'
        }
        if contact_id:
            case_data['ContactId'] = contact_id
            
        result = sf.Case.create(case_data)
        return {"status": "success", "case_id": result['id']}
    except Exception as e:
        return {"status": "failed", "error": str(e)}
