# pc-budget-api

ゲーム・解像度・予算を入力すると、おすすめのCPU/GPU構成と想定FPSを返すPC構成診断APIです。
Platform Engineerとしての学習を目的に、FastAPI → Docker → CI/CD → IaC → クラウドデプロイの順でステップアップしながら構築しています。

## API概要

`POST /recommend` に予算・対象ゲーム・解像度を渡すと、推奨CPU・GPU・想定価格・想定FPSを返します。

対応ゲーム: APEX / モンハンワイルズ / FF14
対応解像度: FHD / WQHD / 4K

### リクエスト例

```json
{
  "budget": 20,
  "game": "APEX",
  "resolution": "WQHD"
}
```

### レスポンス例

```json
{
  "cpu": "Ryzen 7 7700",
  "gpu": "RTX5070",
  "price": 200000,
  "expected_fps": 143
}
```

## 使用技術

- 言語: Python 3.12
- フレームワーク: FastAPI / Pydantic
- ASGIサーバー: Uvicorn
- コンテナ: Docker
- （今後追加予定）GitHub Actions / Terraform / AWS

## 構成

```
pc-budget-api/
├── app/
│   ├── main.py        # FastAPIエントリポイント（ルーティング）
│   ├── models.py       # リクエスト/レスポンスのスキーマ（Pydantic）
│   └── recommend.py    # 予算・ゲーム・解像度からおすすめ構成を算出するロジック
├── Dockerfile          # アプリのコンテナイメージ化手順
├── .dockerignore        # イメージビルド時に除外するファイル
├── requirements.txt
└── README.md
```

## 起動方法

### ローカル（venv）

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Docker

```bash
docker build -t pc-budget-api .
docker run -p 8000:8000 pc-budget-api
```

起動後、いずれの方法でも http://127.0.0.1:8000/docs からSwagger UIで動作確認できます。

### 動作確認（curl）

```bash
curl -X POST http://127.0.0.1:8000/recommend -H "Content-Type: application/json" -d "{\"budget\": 20, \"game\": \"APEX\", \"resolution\": \"WQHD\"}"
```

## 今後の予定（学習ロードマップ）

1. FastAPI単体動作 — 完了
2. Dockerコンテナ化 — 完了
3. GitHub Actionsでテスト/Lint CI — 予定
4. Terraformでインフラ定義 — 予定
5. AWS（ECS/Fargate等）へデプロイ — 予定
