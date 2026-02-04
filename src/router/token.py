import jwt
from datetime import datetime, timezone, timedelta
key = "secret"

def write_token(data): 
    payload = {
        **data, 
        "exp": datetime.now(tz=timezone.utc) + timedelta(minutes=20)
    }

    token = jwt.encode(payload, "secret", algorithm='HS256')

    return token

def decode_token(token, output=False): 
    try:
        decoded = jwt.decode(token, "secret", algorithms=["HS256"])
        if output: 
            return decoded
        
        return True
    
    except Exception as e: 
        print(e)
        return False
        