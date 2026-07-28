# Hotel PMS

PySide6 + MySQL로 만든 데스크톱 호텔 관리 프로그램(PMS)입니다.

## 주요 기능

- 로그인 (관리자/직원 권한 구분)
- 객실 등록 및 상태 관리 (공실/청소중/투숙중/사용불가)
- 예약 등록 및 관리
- 고객 정보 등록 및 조회
- 대시보드 (객실 현황 요약)
- 객실 업그레이드 처리

## 기술 스택

- Python
- PySide6 (Qt Designer로 UI 설계 후 `.ui` → `.py` 변환)
- MySQL (pymysql)

## 프로젝트 구조

```
main.py            # 실행 진입점
model/             # DB 접근 및 비즈니스 로직
view/              # Qt Designer로 생성된 화면 레이아웃
window/            # 화면 동작(이벤트 처리) 로직
ui/                # Qt Designer 원본 .ui 파일
hotel_schema_dummy_data.sql  # DB 스키마 + 더미 데이터
```

## 실행 방법

1. 의존성 설치

   ```bash
   pip install pymysql PySide6
   ```

2. MySQL에 스키마/더미 데이터 적용

   ```bash
   mysql -u root -p < hotel_schema_dummy_data.sql
   ```

3. 환경변수로 DB 접속 정보 설정 (`.env.example` 참고)

   ```bash
   export DB_HOST=localhost
   export DB_USER=root
   export DB_PASSWORD=<본인 비밀번호>
   export DB_NAME=hotel_db
   ```

4. 실행

   ```bash
   python main.py
   ```
