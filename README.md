# 電子商品マーケットプレイス

画像・動画・PDFなどの電子商品を売買するアプリです。決済と出金にはStripeのテスト環境を使います。

## 技術構成

| 区分 | 技術 |
|---|---|
| フロントエンド | Next.js、React、TypeScript |
| バックエンド | Django、Django REST framework |
| DB | PostgreSQL |
| Webサーバー | nginx |
| 決済 | Stripe Checkout、Stripe Connect、Stripe CLI |
| 実行環境 | Docker Compose |

## 必要なもの

- Docker Desktop
- Stripeアカウント（サンドボックス）

## Stripeの準備

1. Stripeダッシュボードでサンドボックスに切り替える
2. Connectの初期設定を完了する（事業形態はマーケットプレイス）
3. 「開発者」→「APIキー」で`sk_test_`から始まるシークレットキーを控える

本番用のキー（`sk_live_`）は使わないでください。

## 起動方法

PowerShellでプロジェクトのフォルダに移動して実行します。

```powershell
Copy-Item .env.example .env
notepad .env
```

`.env`に次の値を設定します。

| 変数 | 内容 |
|---|---|
| `STRIPE_SECRET_KEY` | `sk_test_`から始まるシークレットキー |
| `DJANGO_SECRET_KEY` | 任意の長いランダムな文字列 |
| `POSTGRES_PASSWORD` | DBのパスワード（初回起動前に決める） |

```powershell
docker compose up --build
```

Webhookの署名キーは`stripe-cli`コンテナが自動で受け渡すため、設定は不要です。

## 管理者の作成

起動したまま、別のPowerShellで実行します。
以下のコマンドで管理者アカウントを作成します

```powershell 
docker compose exec backend python manage.py createsuperuser
```

## URL

| 画面 | URL |
|---|---|
| サイト | http://localhost |
| 管理画面 | http://localhost/admin/ |

## テスト用の値

| 項目 | 値 |
|---|---|
| カード番号 | `4000 0000 0000 0077`（残高がすぐ出金可能になる） | 
| 有効期限 | 未来の日付 |
| CVC | 任意の3桁 |

## よく使うコマンド

| 操作 | コマンド |
|---|---|
| 停止 | `docker compose down` |
| ログ確認 | `docker compose logs -f backend stripe-cli` |
| backendの変更を反映 | `docker compose up -d --build backend` の後に `docker compose restart nginx` |
| frontendの変更を反映 | `docker compose up -d --build frontend` の後に `docker compose restart nginx` |
| `.env`の変更を反映 | `docker compose up -d --force-recreate backend stripe-cli` の後に `docker compose restart nginx` |
| DBとアップロードを削除 | `docker compose down -v` |


