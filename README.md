# default-project

標準化的 Python 專案骨架（src-layout）。

## 環境需求

- Python >= 3.10
- pip

## 安裝

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate    # Linux / macOS

pip install -e ".[dev]"
```

## 設定

複製環境變數範例檔並填寫實際值：

```bash
copy .env.example .env
```

設定由 `src/default_project/config.py` 透過環境變數載入（支援 `.env` 檔案）。

## 使用

```bash
default-project                  # 執行 CLI（入口 main.py）
python -m default_project        # 或直接以模組執行
```

## 開發指令

```bash
pytest                            # 執行測試
ruff check .                      # Lint 檢查
ruff format .                     # 自動格式化
```

## 專案結構

```
.
├── src/default_project/   # 套件原始碼（src-layout）
│   ├── config.py         # 設定載入（環境變數 + .env）
│   └── main.py           # CLI 入口
├── tests/                # 測試
├── pyproject.toml         # 專案設定（建置/lint/test）
├── .env.example          # 環境變數範例
└── .gitignore
```

## 授權

MIT License。