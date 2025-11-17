# ZIP 파일 생성 및 파일 추가
import zipfile
import os

RESULT_DIR = 'FLASK(STUDY)'

zip_flle = zipfile.ZipFile('results.zip', 'w')

for root, dirs, files in os.walk(RESULT_DIR):
    for file in files:
        zip_flle.write(os.path.join(root, file))

zip_flle.close()

print("==============================")

"""퀴즈
1. RSS 서비스에서 list.txt 파일의 정보를 수집한다.  (주의 : 데이터가 매칭이 안되면 제외)
2. Feedparser를 이용해서 정보를 수집
2. 수집된 정보를 xlsx 파일에 리스트별로 저장(3개 파일)한다.
3. rss_results 폴더에 3개의 xlsx 파일이 저장이 될 것이다.
4. 결과 값 디렉터리를 압축을 한다.
5. zip 파일을 FTP에서 전송한다.


list.txt 파일 내용
https://www.dailysecu.com/rss/allArticle.xml
https://www.dailysecu.com/rss/S1N2.xml
https://www.dailysecu.com/rss/clickTop.xml"""

import feedparser
from openpyxl import Workbook
import os
import zipfile
import ftplib

##RSS 서비스 대상으로 정보 수집 및 엑셀 파일 저장
RESULT_DIR = "rss_results"

if not os.path.exists(RESULT_DIR):
    os.makedirs(RESULT_DIR)

with open('list.txt', 'r', encoding='UTF-8') as file:
    rss_urls = file.readlines()

    for index, url in enumerate(rss_urls):
        feed = feedparser.parse(url)
        
        # 워크북과 워크시트를 생성합니다.
        wb = Workbook()
        ws = wb.active
        ws.title = f"{index+1}번째 Data"

        # 첫 번째 행에 헤더를 작성합니다.
        ws.append(["제목", "링크", "요약", "작성자", "날짜"])

        # 데이터를 행 단위로 작성합니다.
        for entry in feed.entries:
            row = [
                entry.title,
                entry.link,
                entry.description,
                entry.author,
                entry.published
            ]
            ws.append(row)

        # 엑셀 파일로 저장합니다.
        file_path = os.path.join(RESULT_DIR, f'{index+1}_result.xlsx')
        wb.save(file_path)


##결과 값을 result.zip 파일로 저장
zip_file = zipfile.ZipFile("result.zip", "w")

for root, dirs, files in os.walk(RESULT_DIR):
    for file in files:
        zip_file.write(os.path.join(root, file))

zip_file.close()

##FTP 서버에 결과 값을 보낸다.
hostname = "192.168.000.000"
ftp = ftplib.FTP(hostname)
ftp.login('msfadmin','msfadmin')
ftp.retrlines('LIST')

with open("result.zip", "rb") as f:
    ftp.storbinary(f"STOR result.zip",f)

print(f"현재작업디렉터리：{ftp.pwd()}")
ftp.retrlines('LIST')
ftp.quit()

