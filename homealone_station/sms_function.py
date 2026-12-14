import requests

def send_sms(msg) :

    API_key = "deleted"

    payload = {
        "key": API_key,
        "user_id": "deleted",
        "sender": "deleted",
        "receiver": "deleted",
        "msg": msg,
        "testmode_yn":'Y'
    }

    try:
        response = requests.post('https://apis.aligo.in:443', data=payload)
        print(response.json())
        if(response.json()['result_code']!='1'):
            print("alert!! message didn't sent")
    except:
        print("alert message didn't sent")
