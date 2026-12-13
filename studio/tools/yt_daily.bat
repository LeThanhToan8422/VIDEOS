@echo off
rem Chạy hằng ngày (Task Scheduler "SDT_YouTube_Daily"): đăng tiếp hàng đợi YouTube SAU ĐỒNG TIỀN.
rem Hạn mức upload YouTube reset ~15:00 giờ VN. Hết hàng đợi thì tự xóa tác vụ.
cd /d D:\Projects\VIDEOS
echo ==== %date% %time% >> build\yt_daily.log
python -X utf8 -u studio\tools\publish.py run --platform youtube --go >> build\yt_daily.log 2>&1
python -X utf8 studio\tools\publish.py status > build\_yt_status.txt 2>&1
findstr /C:"YO:error" /C:"YO:-" build\_yt_status.txt >nul
if errorlevel 1 (
  echo Het hang doi YouTube, xoa tac vu >> build\yt_daily.log
  schtasks /delete /tn SDT_YouTube_Daily /f >> build\yt_daily.log 2>&1
)
