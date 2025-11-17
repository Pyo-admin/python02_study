# Webhook URL 방법을 이용한 슬랙 채널 메시지 전송
import requests

slack_url = "https://hooks.slack.com/" #여러분의 Slack API 주소

def sendSlackWebHook(strText):
    headers = {
        "Content-type": "application/json"
    }
    
    data = {
        "text": strText
    }
    res = requests.post(slack_url, headers=headers, json=data)

    if res.status_code == 200:
        return "OK"
    else:
        return "Error"

print(sendSlackWebHook("Webhook URL 방법을 이용한 슬랙 채널 메시지 전송"))

print("===================================") #Slack 메시지 전송 자동화
# pip install slack-sdk
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

# Slack API 토큰과 메시지를 보낼 채널 설정
SLACK_API_TOKEN = "xoxb-99"
SLACK_CHANNEL = "C09"

def send_message(channel, text):
    # WebClient 인스턴스 생성하고, 생성자에 Slack API 토큰을 전달합니다.
    client = WebClient(token=SLACK_API_TOKEN)
    
    try:
        # chat_postMessage 메서드를 사용하여 메시지를 slack 채널에 전송합니다.
        response = client.chat_postMessage(
            channel=channel,
            text=text
        )
        # 응답을 출력하여 메시지 전송 성공 여부를 확인합니다.
        print("Message sent successfully:", response["message"]["text"])
    except SlackApiError as e:
        # 메시지 전송 중 발생한 에러를 캐치하고, 에러 메시지를 출력합니다.
        print("Error sending message:", e.response["error"])

# 메시지 전송 함수 호출
send_message(SLACK_CHANNEL, "Slack 메시지 전송 자동화 테스트입니다!")

print("===================================") #Slack 파일 업로드 및 메시지 전송 자동화

from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

# Slack API 토큰과 메시지를 보낼 채널 설정
SLACK_API_TOKEN = "x"
SLACK_CHANNEL = "C"
# 채널 접근 후 URL 뒤에서 확인 가능

def upload_file(channel, file_path, message):
    # WebClient 인스턴스 생성
    client = WebClient(token=SLACK_API_TOKEN)
    
    try:
        # 파일을 Slack 채널에 업로드하고, 해당 파일에 메시지를 추가합니다.
        response = client.files_upload_v2(
            channel=channel, 
            file=file_path,
            initial_comment=message
        )
        # 업로드 성공 메시지 출력
        print("File uploaded successfully:", response["file"]["name"])
    except SlackApiError as e:
        # 에러 처리
        print("Error uploading file:", e.response["error"])

# 파일 업로드 및 메시지 전송 함수 호출
upload_file(SLACK_CHANNEL, "list.txt", "Slack 파일 업로드 및 메시지 전송 자동화 테스트입니다!")

print("===================================") #files_upload_v2() method
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

SLACK_API_TOKEN = "x"
SLACK_CHANNEL = "C"

client = WebClient(token=SLACK_API_TOKEN)

try:
    response = client.files_upload_v2( # files_upload_v2 함수는 Slack의 웹 API를 사용하여 파일을 Slack 채널이나 개인 메시지로 업로드하는데 사용되는 메소드
        channel=SLACK_CHANNEL, # 파일을 업로드할 채널의 ID 또는 콤마로 구분된 채널의 ID 목록
        file=r"C:\Users\pmiwo\github(test)\flask(study)\file.slack.py", # 업로드할 파일의 경로
        initial_comment="Here is the document we discussed.", # 파일과 함께 전송할 메시지
        filename="document.pdf", # 업로드할 파일의 이름을 명시적으로 지정. 지정하지 않으면 원본 파일 이름을 사용
        title="slack_test" # 파일에 제목 추가
    )
    print("File uploaded successfully:", response["file"]["name"])
except SlackApiError as e:
    print("Error uploading file:", e.response["error"])

print("===================================") # 실습과제
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
import os, time

DIRECTORY_TO_WATCH = 'uploads'

if not os.path.exists(DIRECTORY_TO_WATCH):
    os.makedirs(DIRECTORY_TO_WATCH)
    print(f"'{DIRECTORY_TO_WATCH}' 폴더가 존재하지 않아 새로 생성되었습니다.")
# Slack API 토큰과 메시지를 보낼 채널 설정
SLACK_API_TOKEN = "x"
SLACK_CHANNEL = "C"

# 채널 접근 후 URL 뒤에서 확인 가능
def upload_file(channel, file_path, message):
    # WebClient 인스턴스 생성
    client = WebClient(token=SLACK_API_TOKEN)
    
    try:
        # 파일을 Slack 채널에 업로드하고, 해당 파일에 메시지를 추가합니다.
        response = client.files_upload_v2(
            channel=channel, 
            file=file_path,
            initial_comment=message
        )
        # 업로드 성공 메시지 출력
        print("File uploaded successfully:", response["file"]["name"])
    except SlackApiError as e:
        # 에러 처리
        print("Error uploading file:", e.response["error"])

if __name__ == "__main__":
    previous_files = set(os.listdir(DIRECTORY_TO_WATCH))
    while True:
        time.sleep(1)
        print("모니터링 중...")
        current_files = set(os.listdir(DIRECTORY_TO_WATCH))
        new_files = current_files - previous_files
        for file in new_files:
            file_path = os.path.join(DIRECTORY_TO_WATCH, file)
            upload_file(SLACK_CHANNEL, file_path,"파일이 탐지가 되었습니다.")
        previous_files = current_files

        