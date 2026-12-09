# 필터맞춤 사이트 원본

- `data.json`: 필터 데이터. 항목 형식
  - `b` 브랜드, `m` 적용 모델/시리즈, `c` 필터 코드, `n` 필터 설명
  - `t` = `o`(제조사 필터 코드) 또는 `c`(호환 필터), `s` = 출처 키(build.py의 SRC), `l` = 쿠팡 파트너스 링크(없으면 쿠팡 검색으로 대체)
  - `k` = `정수기`이면 정수기 페이지에 표시(없으면 공기청정기)
- `build.py`: `python3 src/build.py` 실행 시 저장소 루트에 index.html, brand/*.html, water.html, privacy.html, sitemap.xml 생성
- `pending_links.txt`: 파트너스 링크가 아직 없는 필터 코드 목록
- 원칙: 공개 자료로 확인된 항목만 추가, 각 항목에 출처 키 필수
