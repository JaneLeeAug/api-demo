# 待辦事項 API 示範

這個 Python + FastAPI 範例不需要資料庫或 API 金鑰。待辦事項只存在記憶體，伺服器重啟後會清空。

## 在 Windows 啟動

安裝 Python 3.10 或更新版本後，在本資料夾開啟 PowerShell：

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000
```

如果使用 Windows 的 `py` 啟動器，第一行可改成 `py -3 -m venv .venv`。

啟動後，打開 [互動式 API 文件（Swagger UI）](http://127.0.0.1:8000/docs) 試用，或另外開一個 PowerShell 視窗執行以下指令。按 `Ctrl+C` 可停止伺服器。

## 呼叫 API

```powershell
$url = 'http://127.0.0.1:8000/todos'
(Invoke-WebRequest -UseBasicParsing -Uri $url).Content
(Invoke-WebRequest -UseBasicParsing -Uri $url -Method Post -ContentType 'application/json' -Body '{"title":"Buy milk"}').Content
(Invoke-WebRequest -UseBasicParsing -Uri $url).Content
```

- `GET /todos` 回傳 `200 OK` 與待辦清單。第一次查詢會看到 `[]`。
- `POST /todos` 回傳 `201 Created` 與新增的項目，例如 `{"title":"Buy milk","id":1}`。
- 若缺少 `title`、只有空白或超過 100 個字元，API 會回傳 `422`，且不會新增項目。
