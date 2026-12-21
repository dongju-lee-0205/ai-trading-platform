from dotenv import load_dotenv
import os
import requests

load_dotenv()

KIWOOM_BASE_URL = os.getenv("KIWOOM_BASE_URL")
KIWOOM_APP_KEY = os.getenv('KIWOOM_APP_KEY')
KIWOOM_APP_SECRET = os.getenv('KIWOOM_APP_SECRET')


def get_access_token():
    # 1. 환경변수 로드
    env_vars = {
        'KIWOOM_BASE_URL': KIWOOM_BASE_URL,
        'KIWOOM_APP_KEY': KIWOOM_APP_KEY,
        'KIWOOM_APP_SECRET': KIWOOM_APP_SECRET
    }

    missing_vars = [name for name, value in env_vars.items() if not value]

    if missing_vars:
        raise ValueError(f"환경변수 누락: {', '.join(missing_vars)}")
    

    # 2. 요청 데이터
    url =  KIWOOM_BASE_URL + '/oauth2/token'
	
    headers = {
        'Content-Type': 'application/json;charset=UTF-8', # 컨텐츠타입
    }

    data = {
        'grant_type': 'client_credentials',  # grant_type
        'appkey': KIWOOM_APP_KEY,  # 앱키
        'secretkey': KIWOOM_APP_SECRET,  # 시크릿키
    }


    # 3. POST
    response = requests.post(url, headers=headers, json=data, timeout=5)
    response.raise_for_status()
    
    result = response.json()
    token, code = result.get('token'), result.get('return_code')

    if code != 0:
        raise ValueError(result.get('return_msg'))
    
    if not token:
        raise ValueError('Access token이 없음')

    return token


if __name__ == '__main__':
    get_access_token()
    print('Access token 발급 성공')
