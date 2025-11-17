# VMware Workstation 설치
# Open - Metasploitable.vmx 파일을 VMware Workstation에서 엽니다.
# 가상 머신을 시작합니다.
# 사용자 이름: msfadmin
# 비밀번호: msfadmin
# ifconfig 명령어를 사용하여 IP 주소를 확인합니다.
# 192.168.000.000

import ftplib # FTP 라이브러리 ftplib 임포트
hostname = "192.168.000.000"
ftp = ftplib.FTP(hostname) # FTP 서버 연결 시도
ftp.login('msfadmin', 'msfadmin') # FTP 서버 로그인
ftp.retrlines('LIST') # 디렉터리 리스트 가져오기
ftp.quit() # FTP 연결 종료

"""print("=================================")
ftp.retrlines('LIST') # 디렉터리 리스트 가져오기
ftp.nlst() # 현재 디렉토리 또는 지정된 디렉토리의 파일 및 서브디렉토리 목록만 간단히 나열
ftp.retrbinary('RETR README.txt', open('README.txt', 'wb').write) # 서버에서 파일을 검색하여 다운로드
ftp.storbinary('STOR upload.txt', open('upload.txt', 'rb')) # 로컬 파일을 서버에 저장 및 파일 업로드
ftp.delete('obsolete.txt') # 서버에서 특정 파일 삭제
ftp.mkd('new_directory') # 서버에 새 디렉토리 생성
ftp.rmd('old_directory') # 서버에서 디렉토리 삭제
ftp.pwd() # 현재 작업 디렉토리의 경로를 표시
ftp.cwd('subdirectory') # 현재 작업 디렉토리를 변경"""

print("=================================") # mkd->rmd로 테스트
import ftplib

hostname = "192.168.000.000"
ftp = ftplib.FTP(hostname)
ftp.login('msfadmin','msfadmin')
print(ftp.pwd())
ftp.retrlines('LIST')
print("===============")
ftp.mkd("new_folder")
ftp.retrlines('LIST')
print("===============")
ftp.cwd("vulnerable")
ftp.retrlines('LIST')
ftp.quit()

print("================================") # storbinary method
import ftplib

def upload_file(ftp, filename):
    with open(filename, 'rb') as f:
        ftp.storbinary(f'STOR {filename}', f)


hostname = "192.168.000.000"
ftp = ftplib.FTP(hostname)
ftp.login('msfadmin', 'msfadmin')
upload_file(ftp, 'malwares.txt')
ftp.retrlines('LIST')
ftp.quit()

print("================================") # retrbinary method
import ftplib

def download_file(ftp, filename):
    with open(filename, 'wb') as f:
        ftp.retrbinary(f'RETR {filename}', f.write)

ftp = ftplib.FTP("192.168.000.000")
ftp.login('msfadmin','msfadmin')
download_file(ftp, 'example.txt')
ftp.quit()

print("================================") # 다른 이름으로 저장
import ftplib

def download_file(ftp, filename):
    with open(f'new_{filename}', 'wb') as f:
        ftp.retrbinary('RETR ' + filename, f.write)

ftp = ftplib.FTP("192.168.000.000")
ftp.login('msfadmin','msfadmin')
download_file(ftp, 'example.txt')
ftp.quit()

print("================================") # 정의 함수로 만든 사례
import ftplib

def upload_file(ftp, filename):
    with open(filename, 'rb') as f:
        ftp.storbinary(f'STOR {filename}', f)

def main():
    hostname = "192.168.000.000"
    ftp = ftplib.FTP(hostname)
    ftp.login('msfadmin', 'msfadmin')
    upload_file(ftp, 'malwares.txt')
    ftp.retrlines('LIST')
    ftp.quit()

if __name__ == "__main__":
    main()
    
